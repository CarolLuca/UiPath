import uuid
from datetime import datetime
from typing import Any, Dict, Optional

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.dialects.sqlite import JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base


def _generate_uuid() -> str:
    return str(uuid.uuid4())


class Workbook(Base):
    __tablename__ = "workbooks"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_generate_uuid)
    name: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    sheets: Mapped[list["Sheet"]] = relationship(
        "Sheet", back_populates="workbook", cascade="all, delete-orphan", lazy="selectin"
    )


class Sheet(Base):
    __tablename__ = "sheets"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_generate_uuid)
    workbook_id: Mapped[str] = mapped_column(String, ForeignKey("workbooks.id"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    order: Mapped[int] = mapped_column(Integer, default=0)
    data: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, default=lambda: {"cells": {}})
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    workbook: Mapped[Workbook] = relationship("Workbook", back_populates="sheets")
