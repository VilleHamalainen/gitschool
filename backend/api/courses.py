from fastapi import APIRouter, Depends, HTTPException, Form
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from backend.db.session import get_db
from backend.models.course import Course
from backend.models.user import User
from typing import Optional

router = APIRouter(prefix="/courses", tags=["courses"])

@router.get("/")
def get_courses(db: Session = Depends(get_db)):
    courses = db.query(Course).all()
    return courses

@router.post("/")
def create_course(name: str = Form(...), owner_id: int = Form(...), db: Session = Depends(get_db)):
    # Check if owner exists
    owner = db.query(User).filter(User.id == owner_id).first()
    if not owner:
        # Create a mock user on-the-fly if not present
        owner = User(github_id=owner_id + 1000, username=f"teacher_{owner_id}", avatar_url="")
        db.add(owner)
        db.commit()
        db.refresh(owner)

    course = Course(name=name, owner_id=owner.id)
    db.add(course)
    db.commit()
    db.refresh(course)
    
    # Redirect back to home page or list HTML response
    return RedirectResponse(url="/", status_code=303)

@router.get("/{course_id}")
def get_course_detail(course_id: int, db: Session = Depends(get_db)):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return {
        "id": course.id,
        "name": course.name,
        "owner_id": course.owner_id,
        "owner_username": course.owner.username,
        "assignments": [{"id": a.id, "name": a.name} for a in course.assignments]
    }
