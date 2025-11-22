import { Component, EventEmitter, Input, OnChanges, Output, SimpleChanges } from "@angular/core";
import { ApiService } from "../shared/services/api.service";
import { Sheet } from "../shared/types";
import { colLettersToIndex, indexToColumn } from "./sheet.utils";

@Component({
  selector: "app-sheet",
  templateUrl: "./sheet.component.html",
  styleUrls: ["./sheet.component.css"],
})
export class SheetComponent implements OnChanges {
  @Input() workbookId?: string;
  @Input() sheet?: Sheet;
  @Output() sheetChange = new EventEmitter<Sheet>();

  indexToColumn = indexToColumn;
  grid: any[][] = [];
  selected = { row: 1, col: 1 };
  editValue = "";
  loading = false;

  constructor(private api: ApiService) {}

  ngOnChanges(changes: SimpleChanges) {
    if (changes["sheet"] && this.sheet && this.workbookId) {
      this.loadSheet();
    }
  }

  loadSheet() {
    if (!this.sheet || !this.workbookId) return;
    this.loading = true;
    this.api.getSheet(this.workbookId, this.sheet.name).subscribe({
      next: (sheet) => {
        this.sheet = sheet;
        this.sheetChange.emit(sheet);
        this.grid = this.toGrid(sheet);
      },
      complete: () => (this.loading = false),
    });
  }

  toGrid(sheet: Sheet): any[][] {
    const cells = sheet.data?.cells || {};
    let maxRow = 5;
    let maxCol = 5;
    Object.keys(cells).forEach((key) => {
      const match = key.match(/([A-Z]+)([0-9]+)/);
      if (!match) return;
      const col = colLettersToIndex(match[1]);
      const row = parseInt(match[2], 10);
      maxRow = Math.max(maxRow, row);
      maxCol = Math.max(maxCol, col);
    });

    const grid: any[][] = [];
    for (let r = 1; r <= maxRow; r++) {
      const row: any[] = [];
      for (let c = 1; c <= maxCol; c++) {
        const key = `${indexToColumn(c)}${r}`;
        row.push(cells[key]?.v ?? "");
      }
      grid.push(row);
    }
    return grid;
  }

  selectCell(r: number, c: number) {
    this.selected = { row: r, col: c };
    const val = this.grid[r - 1]?.[c - 1] ?? "";
    this.editValue = val;
  }

  saveCell() {
    if (!this.workbookId || !this.sheet) return;
    const range = `${indexToColumn(this.selected.col)}${this.selected.row}:${indexToColumn(this.selected.col)}${this.selected.row}`;
    this.api.writeRange(this.workbookId, this.sheet.name, range, [[this.editValue]]).subscribe(() => this.loadSheet());
  }
}
