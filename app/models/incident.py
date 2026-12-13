from datetime import datetime

from sqlalchemy import (
    Integer,
    String,
    Text,
    DateTime,
    CheckConstraint,
    func
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Incident(Base):
    __tablename__ = "incidents"

    __table_args__ = (
        CheckConstraint(
            "priority IN ('low', 'medium', 'high')",
            name="ck_incidents_priority"
        ),
        CheckConstraint(
            "status IN ('open', 'in_progress', 'resolved')",
            name="ck_incidents_status"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )

    store_id: Mapped[int] = mapped_column(
        Integer, nullable=False
    )

    issue: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    priority: Mapped[str] = mapped_column(
        String(10), nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        server_default="open"
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now()
    )