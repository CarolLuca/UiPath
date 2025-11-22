from datetime import datetime
from typing import Dict, List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Sheet, Workbook
from app.utils.sheets import read_range, write_range


def list_workbooks(db: Session) -> List[Workbook]:
    return list(db.scalars(select(Workbook)).all())


def get_workbook(db: Session, workbook_id: str) -> Workbook | None:
    return db.get(Workbook, workbook_id)


def create_workbook(db: Session, name: str) -> Workbook:
    workbook = Workbook(name=name)
    db.add(workbook)
    db.commit()
    db.refresh(workbook)
    return workbook


def create_sheet(db: Session, workbook: Workbook, name: str, order: Optional[int] = None, template: str | None = None) -> Sheet:
    order_value = order if order is not None else len(workbook.sheets)
    sheet = Sheet(workbook_id=workbook.id, name=name, order=order_value, data=_template_data(template))
    db.add(sheet)
    db.commit()
    db.refresh(sheet)
    return sheet


def get_sheet(db: Session, workbook_id: str, sheet_name: str) -> Sheet | None:
    stmt = select(Sheet).where(Sheet.workbook_id == workbook_id, Sheet.name == sheet_name)
    return db.scalars(stmt).first()


def read_sheet_range(sheet: Sheet, range_str: str) -> List[List[object]]:
    cells = sheet.data.get("cells", {}) if sheet.data else {}
    return read_range(cells, range_str)


def write_sheet_range(db: Session, sheet: Sheet, range_str: str, values: List[List[object]]) -> Sheet:
    cells = sheet.data.get("cells", {}) if sheet.data else {}
    updated_cells = write_range(cells, range_str, values)
    sheet.data = {"cells": updated_cells}
    sheet.updated_at = datetime.utcnow()
    db.add(sheet)
    db.commit()
    db.refresh(sheet)
    return sheet


def _template_data(template: str | None) -> Dict[str, Dict]:
    if not template or template == "empty":
        return {"cells": {}}
    if template == "equity_overview":
        return {
            "cells": {
                "A1": {"v": "Ticker"},
                "B1": {"v": "Company"},
                "C1": {"v": "Market Cap"},
                "D1": {"v": "P/E"},
                "E1": {"v": "Sector"},
                "F1": {"v": "Country"},
                "G1": {"v": "FOS"},
                "A3": {"v": "Sub-score"},
                "B3": {"v": "Value"},
                "A4": {"v": "Growth Outlook"},
                "A5": {"v": "Profitability"},
                "A6": {"v": "Balance Sheet"},
                "A7": {"v": "Sentiment"},
                "A8": {"v": "Valuation"},
                "A9": {"v": "Risk"},
            }
        }
    if template == "valuation_model":
        return {
            "cells": {
                "A1": {"v": "Assumption"},
                "B1": {"v": "Value"},
                "A2": {"v": "Revenue Growth"},
                "B2": {"v": 0.05},
                "A3": {"v": "Margin Improvement"},
                "B3": {"v": 0.01},
                "A5": {"v": "Resulting FOS"},
                "B5": {"v": 50},
            }
        }
    if template == "comparables":
        return {
            "cells": {
                "A1": {"v": "Ticker"},
                "B1": {"v": "P/E"},
                "C1": {"v": "EV/EBITDA"},
                "D1": {"v": "ROE"},
                "E1": {"v": "FOS"},
            }
        }
    return {"cells": {}}
