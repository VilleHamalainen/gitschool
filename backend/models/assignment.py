from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.db.base import Base
from typing import List

class Assignment(Base):
    __tablename__ = "assignments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    course_id: Mapped[int] = mapped_column(Integer, ForeignKey("courses.id"))
    name: Mapped[str] = mapped_column(String, nullable=False, index=True)
    config_path: Mapped[str] = mapped_column(String, default="config.yml")
    template_repo_url: Mapped[str] = mapped_column(String, nullable=True)

    course: Mapped["Course"] = relationship("Course", back_populates="assignments")
    student_repos: Mapped[List["StudentRepo"]] = relationship("StudentRepo", back_populates="assignment", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<Assignment {self.name}>"
