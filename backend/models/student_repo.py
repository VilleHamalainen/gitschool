from sqlalchemy import String, Integer, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.db.base import Base
from typing import List, Optional
from datetime import datetime

class StudentRepo(Base):
    __tablename__ = "student_repos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    assignment_id: Mapped[int] = mapped_column(Integer, ForeignKey("assignments.id"))
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"))
    repo_full_name: Mapped[str] = mapped_column(String, nullable=False, index=True)
    last_push: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    last_ci_status: Mapped[Optional[str]] = mapped_column(String, default="pending")

    user: Mapped["User"] = relationship("User", back_populates="student_repos")
    assignment: Mapped["Assignment"] = relationship("Assignment", back_populates="student_repos")
    ci_statuses: Mapped[List["CIStatus"]] = relationship("CIStatus", back_populates="student_repo", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<StudentRepo {self.repo_full_name}>"
