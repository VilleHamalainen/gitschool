from fastapi import APIRouter, Depends, HTTPException, Form
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from backend.db.session import get_db
from backend.models.assignment import Assignment
from backend.models.course import Course

router = APIRouter(tags=["assignments"])

@router.post("/courses/{course_id}/assignments")
def create_assignment(
    course_id: int, 
    name: str = Form(...), 
    config_path: str = Form("config.yml"),
    template_repo_url: str = Form(None),
    db: Session = Depends(get_db)
):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    assignment = Assignment(
        course_id=course_id,
        name=name,
        config_path=config_path,
        template_repo_url=template_repo_url
    )
    db.add(assignment)
    db.commit()
    db.refresh(assignment)
    
    return RedirectResponse(url=f"/course/{course_id}", status_code=303)

@router.get("/assignments/{assignment_id}")
def get_assignment(assignment_id: int, db: Session = Depends(get_db)):
    assignment = db.query(Assignment).filter(Assignment.id == assignment_id).first()
    if not assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    return {
        "id": assignment.id,
        "course_id": assignment.course_id,
        "name": assignment.name,
        "config_path": assignment.config_path,
        "template_repo_url": assignment.template_repo_url,
        "student_repos": [
            {
                "id": sr.id,
                "repo_full_name": sr.repo_full_name,
                "student_name": sr.user.username,
                "last_ci_status": sr.last_ci_status
            }
            for sr in assignment.student_repos
        ]
    }
