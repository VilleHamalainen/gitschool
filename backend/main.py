from fastapi import FastAPI, Depends, Request, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import os

from backend.db.session import engine, get_db
from backend.db.base import Base

# Import all models to register them on the metadata
from backend.models import User, Course, Assignment, StudentRepo, CIStatus

# Import api routers
from backend.api import auth, courses, assignments, repos, dashboard, webhooks

import pprint


# Create database tables automatically for ease of development/testing
Base.metadata.create_all(bind=engine)


app = FastAPI(title="GitSchool Orchestration Layer")

# Include API routers under prefix `/backend`
app.include_router(auth.router, prefix="/backend")
app.include_router(courses.router, prefix="/backend")
app.include_router(assignments.router, prefix="/backend")
app.include_router(repos.router, prefix="/backend")
app.include_router(dashboard.router, prefix="/backend")
app.include_router(webhooks.router, prefix="/backend")

# Setup Jinja2 templates pointing to frontend/templates
# We'll use relative path matching workspace
frontend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "frontend"))
templates_dir = os.path.join(frontend_dir, "templates")

# Fallback: create frontend folders if they didn't exist yet
os.makedirs(templates_dir, exist_ok=True)
os.makedirs(os.path.join(frontend_dir, "static", "css"), exist_ok=True)

templates = Jinja2Templates(directory=templates_dir)

# Mount static files under /static
app.mount("/static", StaticFiles(directory=os.path.join(frontend_dir, "static")), name="static")

# Helper to inject user session into context
def get_user_session(request: Request):
    user_id = request.cookies.get("user_id")
    username = request.cookies.get("username")
    role = request.cookies.get("role", "student") # default
    return {
        "user_id": int(user_id) if user_id else None,
        "username": username,
        "role": role
    }

@app.get("/", response_class=HTMLResponse)
def index_page(request: Request, db: Session = Depends(get_db)):
    session = get_user_session(request)
    if not session["user_id"]:
        return RedirectResponse(url="/backend/auth/login")

    # List all courses
    all_courses = db.query(Course).all()
    # List current student's repositories
    joined_repos = []
    if session["role"] == "student":
        joined_repos = db.query(StudentRepo).filter(StudentRepo.user_id == session["user_id"]).all()
  

    return templates.TemplateResponse(request, 
        "dashboard.html",
        {
            "request": request,
            "session": session,
            "courses": all_courses,
            "joined_repos": joined_repos
        }
    )

@app.get("/course/{course_id}", response_class=HTMLResponse)
def course_detail_page(course_id: int, request: Request, db: Session = Depends(get_db)):
    session = get_user_session(request)
    if not session["user_id"]:
        return RedirectResponse(url="/backend/auth/login")

    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    # For students, show assignments and join button
    # For teachers, show dashboard details of all student repos
    assignments_list = db.query(Assignment).filter(Assignment.course_id == course_id).all()
    
    student_repos_list = []
    if session["role"] == "teacher":
        student_repos_list = db.query(StudentRepo).join(Assignment).filter(Assignment.course_id == course_id).all()

    return templates.TemplateResponse(request,
        "course.html",
        {
            "request": request,
            "session": session,
            "course": course,
            "assignments": assignments_list,
            "student_repos": student_repos_list
        }
    )

@app.get("/assignment/{assignment_id}", response_class=HTMLResponse)
def assignment_detail_page(assignment_id: int, request: Request, db: Session = Depends(get_db)):
    session = get_user_session(request)
    if not session["user_id"]:
        return RedirectResponse(url="/backend/auth/login")

    assignment = db.query(Assignment).filter(Assignment.id == assignment_id).first()
    if not assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")

    student_repos_list = db.query(StudentRepo).filter(StudentRepo.assignment_id == assignment_id).all()

    return templates.TemplateResponse(request,
        "assignment.html",
        {
            "request": request,
            "session": session,
            "assignment": assignment,
            "student_repos": student_repos_list
        }
    )

# HTMX dynamically-polled workflow checker
@app.get("/partials/repo/{repo_id}/status", response_class=HTMLResponse)
def get_repo_status_fragment(repo_id: int, request: Request, db: Session = Depends(get_db)):
    repo = db.query(StudentRepo).filter(StudentRepo.id == repo_id).first()
    if not repo:
        raise HTTPException(status_code=404, detail="Repo not found")
        
    # Simulate a progression of CI statuses if a user clicks or polls to show HTMX updates
    if repo.last_ci_status == "queued":
        repo.last_ci_status = "in-progress"
        db.commit()
    elif repo.last_ci_status == "in-progress":
        repo.last_ci_status = "success" # or failure
        db.commit()

    return templates.TemplateResponse(request,
        "repo_row.html",
        {
            "request": request,
            "repo": repo
        }
    )

# Trigger manual Patch/Update propagation mock endpoint
@app.post("/assignments/{assignment_id}/propagate")
def trigger_patch_propagation(assignment_id: int, request: Request, db: Session = Depends(get_db)):
    session = get_user_session(request)
    if session["role"] != "teacher":
        raise HTTPException(status_code=403, detail="Only teachers can trigger propagation")
        
    assignment = db.query(Assignment).filter(Assignment.id == assignment_id).first()
    if not assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")

    # In actual implementation: run the TeacherZonePatcher on all student repos
    student_repos_list = db.query(StudentRepo).filter(StudentRepo.assignment_id == assignment_id).all()
    for repo in student_repos_list:
        repo.last_ci_status = "queued" # reset status as propagation updates repo and triggers CI
    db.commit()
    
    return RedirectResponse(url=f"/course/{assignment.course_id}", status_code=303)
