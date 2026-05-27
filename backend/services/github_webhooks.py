import logging
from sqlalchemy.orm import Session
from backend.models.student_repo import StudentRepo
from datetime import datetime

logger = logging.getLogger(__name__)

class GitHubWebhookHandler:
    @staticmethod
    def handle_webhook(db: Session, event_type: str, payload: dict) -> bool:
        """
        Handle incoming GitHub Webhooks such as push, workflow_run, etc.
        """
        logger.info(f"Received GitHub webhook event: {event_type}")
        
        if event_type == "push":
            ref = payload.get("ref", "")
            repository = payload.get("repository", {})
            full_name = repository.get("full_name")
            
            logger.info(f"Push detected in {full_name} on {ref}")
            # Update last_push in our database
            student_repo = db.query(StudentRepo).filter(StudentRepo.repo_full_name == full_name).first()
            if student_repo:
                student_repo.last_push = datetime.now(utc=True)
                db.commit()
                return True
                
        elif event_type == "workflow_run":
            workflow_run = payload.get("workflow_run", {})
            repository = payload.get("repository", {})
            full_name = repository.get("full_name")
            conclusion = workflow_run.get("conclusion") or "pending"
            
            logger.info(f"Workflow run for {full_name} finished as {conclusion}")
            student_repo = db.query(StudentRepo).filter(StudentRepo.repo_full_name == full_name).first()
            if student_repo:
                student_repo.last_ci_status = conclusion
                db.commit()
                return True
                
        return False
