import logging

logger = logging.getLogger(__name__)

class RepoProvisioner:
    @staticmethod
    def provision_student_repo(username: str, assignment_name: str) -> str:
        """
        Simulate provisioning a student repository on GitHub.
        Returns the repository full name (e.g., 'username/assignment_name-student').
        """
        repo_full_name = f"gitschool-student-{username}/{assignment_name}"
        logger.info(f"Provisioning repository {repo_full_name} for student {username}")
        # In actual implementation:
        # 1. Authenticate with GitHub using teacher or system token.
        # 2. Create a new repository from the assignment template.
        # 3. Set up student permissions (write access).
        return repo_full_name
