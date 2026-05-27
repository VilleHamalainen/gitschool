from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.db.base import Base
from typing import Optional

class CIStatus(Base):
    __tablename__ = "ci_statuses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    repo_id: Mapped[int] = mapped_column(Integer, ForeignKey("student_repos.id"))
    workflow_run_id: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    status: Mapped[str] = mapped_column(String, default="queued")
    conclusion: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    student_repo: Mapped["StudentRepo"] = relationship("StudentRepo", back_populates="ci_statuses")

    def __repr__(self) -> str:
        return f"<CIStatus repo={self.repo_id} status={self.status} conclusion={self.conclusion}>"
