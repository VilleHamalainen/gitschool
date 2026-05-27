from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from backend.db.session import get_db
from backend.models.assignment import Assignment
from backend.models.student_repo import StudentRepo
from backend.models.user import User
from backend.services.repo_provisioner import RepoProvisioner
from datetime import datetime

router = APIRouter(tags=["repos"])

@router.post("/assignments/{assignment_id}/join")
def join_assignment(assignment_id: int, request: Request, db: Session = Depends(get_db)):
    # Retrieve user from session cookies
    user_id_str = request.cookies.get("user_id")
    if not user_id_str:
        # Fallback for dev: find first user or create one
        user = db.query(User).first()
        if not user:
            user = User(github_id=99999, username="gueststudent", avatar_url="")
            db.add(user)
            db.commit()
            db.refresh(user)
    else:
        user = db.query(User).filter(User.id == int(user_id_str)).first()
        if not user:
            raise HTTPException(status_code=401, detail="Unauthorized")

    assignment = db.query(Assignment).filter(Assignment.id == assignment_id).first()
    if not assignment:
        raise HTTPException(status_code=444, detail="Assignment not found")

    # Check if student already joined
    existing_repo = db.query(StudentRepo).filter(
        StudentRepo.assignment_id == assignment_id,
        StudentRepo.user_id == user.id
    ).first()
    
    if existing_repo:
        return RedirectResponse(url=f"/course/{assignment.course_id}", status_code=303)

    # Provision repository
    repo_full_name = RepoProvisioner.provision_student_repo(user.username, assignment.name)
    
    # Save record
    student_repo = StudentRepo(
        assignment_id=assignment_id,
        user_id=user.id,
        repo_full_name=repo_full_name,
        last_push=datetime.utcnow(),
        last_ci_status="queued"
    )
    db.add(student_repo)
    db.commit()
    db.refresh(student_repo)

    # Redirect to the assignment directory page or class page
    return RedirectResponse(url=f"/course/{assignment.course_id}", status_code=303)

@router.get("/repos/{repo_id}")
def get_repo(repo_id: int, db: Session = Depends(get_db)):
    repo = db.query(StudentRepo).filter(StudentRepo.id == repo_id).first()
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    return {
        "id": repo.id,
        "repo_full_name": repo.repo_full_name,
        "student": repo.user.username,
        "assignment": repo.assignment.name,
        "last_push": repo.last_push,
        "last_ci_status": repo.last_ci_status
    }
