from sqlalchemy import (
    Column, String, Integer, Table, UniqueConstraint, ForeignKey
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship, declarative_base
from sqlalchemy.types import DateTime
from datetime import datetime, timezone
import uuid

Base = declarative_base()

def now_utc():
    return datetime.now(timezone.utc)


# course_professors = Table(
#     "course_professors",
#     Base.metadata,
#     Column("course_id", UUID(as_uuid=True), ForeignKey("courses.id", ondelete="CASCADE"), primary_key=True),
#     Column("professor_id", UUID(as_uuid=True), ForeignKey("professors.id", ondelete="CASCADE"), primary_key=True),
# )


class TimestampMixin:
    created_at = Column(DateTime(timezone=True), default=now_utc, nullable=False)
    updated_at = Column(DateTime(timezone=True), default=now_utc, onupdate=now_utc, nullable=False)

class Department(TimestampMixin, Base):
    __tablename__ = "departments"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    code = Column(String(20), unique=True, nullable=False)
    name = Column(String(255), nullable=False)

    # professors = relationship("Professor", back_populates="department", cascade="all, delete-orphan")
    # courses = relationship("Course", back_populates="department", cascade="all, delete-orphan")
    # students = relationship("Student", back_populates="department")