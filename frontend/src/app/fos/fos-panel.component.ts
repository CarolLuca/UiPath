import { Component, Input } from "@angular/core";

@Component({
  selector: "app-fos-panel",
  templateUrl: "./fos-panel.component.html",
  styleUrls: ["./fos-panel.component.css"],
})
export class FosPanelComponent {
  @Input() data: any;

  get subScores() {
    if (!this.data) return [];
    return [
      { label: "Growth", key: "growth" },
      { label: "Profitability", key: "profitability" },
      { label: "Balance Sheet", key: "balance_sheet" },
      { label: "Sentiment", key: "sentiment" },
      { label: "Valuation", key: "valuation" },
      { label: "Risk", key: "risk" },
    ].map((item) => ({ ...item, value: this.data[item.key] ?? 0 }));
  }
}
