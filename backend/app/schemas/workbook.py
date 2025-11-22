from datetime import datetime
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class SheetBase(BaseModel):
    name: str
    order: int = 0
    data: Dict[str, Any] = Field(default_factory=lambda: {"cells": {}})


class SheetCreate(BaseModel):
    name: str
    order: int | None = None
    template: Optional[str] = None


class SheetUpdateRange(BaseModel):
    range: str
    values: List[List[Any]]


class SheetReadRange(BaseModel):
    range: str


class Sheet(SheetBase):
    id: str
    workbook_id: str

    class Config:
        from_attributes = True


class WorkbookBase(BaseModel):
    name: str


class WorkbookCreate(WorkbookBase):
    pass


class Workbook(WorkbookBase):
    id: str
    created_at: datetime
    updated_at: datetime
    sheets: List[Sheet] = []

    class Config:
        from_attributes = True
