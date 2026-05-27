from sqlalchemy.orm import Session
from backend.models.student_repo import StudentRepo
from backend.models.assignment import Assignment
from backend.models.user import User
import logging

logger = logging.getLogger(__name__)

class DashboardAggregator:
    @staticmethod
    def get_dashboard_data(db: Session, course_id: int) -> list[dict]:
        """
        Query course dashboard data by combining StudentRepo records, Users, Assignments and CIStatus.
        """
        logger.info(f"Aggregating dashboard data for course {course_id}")
        repos = db.query(StudentRepo).join(Assignment).filter(Assignment.course_id == course_id).all()
        
        result = []
        for r in repos:
            result.append({
                "student": r.user.username,
                "repo_name": r.repo_full_name,
                "assignment_name": r.assignment.name,
                "last_push": r.last_push.isoformat() if r.last_push else "Never",
                "ci_conclusion": r.last_ci_status or "unknown"
            })
        return result
