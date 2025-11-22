import io
from typing import List

import openpyxl
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.schemas import workbook as workbook_schema
from app.db import SessionLocal
from app.services import workbook_service
from app.utils.sheets import index_to_column

router = APIRouter(prefix="/api/workbooks", tags=["workbooks"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("", response_model=List[workbook_schema.Workbook])
def list_workbooks(db: Session = Depends(get_db)):
    return workbook_service.list_workbooks(db)


@router.post("", response_model=workbook_schema.Workbook)
def create_workbook(payload: workbook_schema.WorkbookCreate, db: Session = Depends(get_db)):
    return workbook_service.create_workbook(db, payload.name)


@router.get("/{workbook_id}", response_model=workbook_schema.Workbook)
def get_workbook(workbook_id: str, db: Session = Depends(get_db)):
    workbook = workbook_service.get_workbook(db, workbook_id)
    if not workbook:
        raise HTTPException(status_code=404, detail="Workbook not found")
    return workbook


@router.post("/{workbook_id}/sheets", response_model=workbook_schema.Sheet)
def create_sheet(workbook_id: str, payload: workbook_schema.SheetCreate, db: Session = Depends(get_db)):
    workbook = workbook_service.get_workbook(db, workbook_id)
    if not workbook:
        raise HTTPException(status_code=404, detail="Workbook not found")
    return workbook_service.create_sheet(db, workbook, payload.name, payload.order, payload.template)


@router.get("/{workbook_id}/sheets/{sheet_name}", response_model=workbook_schema.Sheet)
def get_sheet(workbook_id: str, sheet_name: str, db: Session = Depends(get_db)):
    sheet = workbook_service.get_sheet(db, workbook_id, sheet_name)
    if not sheet:
        raise HTTPException(status_code=404, detail="Sheet not found")
    return sheet


@router.patch("/{workbook_id}/sheets/{sheet_name}/range")
def write_range(workbook_id: str, sheet_name: str, payload: workbook_schema.SheetUpdateRange, db: Session = Depends(get_db)):
    sheet = workbook_service.get_sheet(db, workbook_id, sheet_name)
    if not sheet:
        raise HTTPException(status_code=404, detail="Sheet not found")
    updated = workbook_service.write_sheet_range(db, sheet, payload.range, payload.values)
    return {"status": "ok", "sheet": updated}


@router.post("/{workbook_id}/sheets/{sheet_name}/read")
def read_range(workbook_id: str, sheet_name: str, payload: workbook_schema.SheetReadRange, db: Session = Depends(get_db)):
    sheet = workbook_service.get_sheet(db, workbook_id, sheet_name)
    if not sheet:
        raise HTTPException(status_code=404, detail="Sheet not found")
    values = workbook_service.read_sheet_range(sheet, payload.range)
    return {"range": payload.range, "values": values}


@router.post("/{workbook_id}/import", response_model=workbook_schema.Workbook)
def import_workbook(workbook_id: str, file: UploadFile = File(...), db: Session = Depends(get_db)):
    workbook = workbook_service.get_workbook(db, workbook_id)
    if not workbook:
        raise HTTPException(status_code=404, detail="Workbook not found")

    content = file.file.read()
    wb = openpyxl.load_workbook(io.BytesIO(content), data_only=False)
    order = len(workbook.sheets)
    for sheet in wb.sheetnames:
        ws = wb[sheet]
        sheet_model = workbook_service.create_sheet(db, workbook, sheet, order=order)
        order += 1
        values = []
        max_row = ws.max_row or 0
        max_col = ws.max_column or 0
        for r in range(1, max_row + 1):
            row_values = []
            for c in range(1, max_col + 1):
                row_values.append(ws.cell(row=r, column=c).value)
            values.append(row_values)
        if values:
            range_str = f"A1:{index_to_column(max_col)}{max_row}"
            workbook_service.write_sheet_range(db, sheet_model, range_str, values)

    return workbook_service.get_workbook(db, workbook_id)


@router.get("/{workbook_id}/export")
def export_workbook(workbook_id: str, db: Session = Depends(get_db)):
    workbook = workbook_service.get_workbook(db, workbook_id)
    if not workbook:
        raise HTTPException(status_code=404, detail="Workbook not found")

    wb = openpyxl.Workbook()
    first = True
    for sheet in workbook.sheets:
        ws = wb.active if first else wb.create_sheet(title=sheet.name)
        ws.title = sheet.name
        first = False
        cells = sheet.data.get("cells", {}) if sheet.data else {}
        for key, value in cells.items():
            column_letters = "".join([ch for ch in key if ch.isalpha()])
            row_number = int("".join([ch for ch in key if ch.isdigit()]))
            ws[f"{column_letters}{row_number}"] = value.get("v")

    stream = io.BytesIO()
    wb.save(stream)
    stream.seek(0)
    headers = {"Content-Disposition": f'attachment; filename="{workbook.name}.xlsx"'}
    return StreamingResponse(stream, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers=headers)
