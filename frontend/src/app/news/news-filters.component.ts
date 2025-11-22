import { Component, EventEmitter, Output } from "@angular/core";

@Component({
  selector: "app-news-filters",
  templateUrl: "./news-filters.component.html",
  styleUrls: ["./news-filters.component.css"],
})
export class NewsFiltersComponent {
  @Output() queryChange = new EventEmitter<string>();
  query = "ASML";

  submit() {
    this.queryChange.emit(this.query);
  }
}
