import { Component, OnInit } from "@angular/core";
import { ApiService } from "../shared/services/api.service";
import { ChatResponse, NewsItem, Sheet, Workbook } from "../shared/types";

@Component({
  selector: "app-workspace",
  templateUrl: "./workspace.component.html",
  styleUrls: ["./workspace.component.css"],
})
export class WorkspaceComponent implements OnInit {
  workbooks: Workbook[] = [];
  selectedWorkbook?: Workbook;
  selectedSheet?: Sheet;
  sources: NewsItem[] = [];
  fosData: any;
  loading = false;

  constructor(private api: ApiService) {}

  ngOnInit() {
    this.loadWorkbooks();
  }

  loadWorkbooks() {
    this.loading = true;
    this.api.listWorkbooks().subscribe({
      next: (wbs) => {
        this.workbooks = wbs;
        if (wbs.length === 0) {
          this.createDefaultWorkbook();
        } else {
          this.selectWorkbook(wbs[0]);
        }
      },
      error: () => (this.loading = false),
      complete: () => (this.loading = false),
    });
  }

  createDefaultWorkbook() {
    this.api.createWorkbook("Research Workbook").subscribe((wb) => {
      this.workbooks = [wb];
      this.selectWorkbook(wb);
    });
  }

  selectWorkbook(wb: Workbook) {
    this.selectedWorkbook = wb;
    this.selectedSheet = wb.sheets[0];
  }

  handleChatResponse(resp: ChatResponse) {
    this.sources = resp.sources || [];
    const fosCall = resp.tool_calls.find((c) => c.name === "compute_fos");
    this.fosData = fosCall?.result;
    if (this.selectedWorkbook) {
      // refresh workbook list so sheet updates reflect new values
      this.api.listWorkbooks().subscribe((wbs) => {
        this.workbooks = wbs;
        const updated = wbs.find((w) => w.id === this.selectedWorkbook?.id);
        if (updated) {
          this.selectedWorkbook = updated;
          if (this.selectedSheet) {
            this.selectedSheet = updated.sheets.find((s) => s.name === this.selectedSheet?.name) || updated.sheets[0];
          }
        }
      });
    }
  }

  handleSheetChange(sheet: Sheet) {
    this.selectedSheet = sheet;
  }
}
