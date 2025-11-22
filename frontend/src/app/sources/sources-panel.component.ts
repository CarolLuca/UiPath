import { Component, Input } from "@angular/core";
import { NewsItem } from "../shared/types";

@Component({
  selector: "app-sources-panel",
  templateUrl: "./sources-panel.component.html",
  styleUrls: ["./sources-panel.component.css"],
})
export class SourcesPanelComponent {
  @Input() sources: NewsItem[] = [];
}
