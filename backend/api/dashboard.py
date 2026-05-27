from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.db.session import get_db
from backend.services.dashboard_aggregator import DashboardAggregator

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

@router.get("/course/{course_id}")
def get_course_dashboard(course_id: int, db: Session = Depends(get_db)):
    data = DashboardAggregator.get_dashboard_data(db, course_id)
    return data

@router.get("/assignment/{assignment_id}")
def get_assignment_dashboard(assignment_id: int, db: Session = Depends(get_db)):
    # Simple aggregation scope for assignment specifically
    from backend.models.student_repo import StudentRepo
    repos = db.query(StudentRepo).filter(StudentRepo.assignment_id == assignment_id).all()
    return [
        {
            "student": r.user.username,
            "repo_name": r.repo_full_name,
            "last_push": r.last_push.isoformat() if r.last_push else "Never",
            "ci_conclusion": r.last_ci_status or "unknown"
        }
        for r in repos
    ]
