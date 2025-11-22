import { Component, OnInit } from "@angular/core";
import { ApiService } from "../shared/services/api.service";
import { NewsItem } from "../shared/types";

@Component({
  selector: "app-news-feed",
  templateUrl: "./news-feed.component.html",
  styleUrls: ["./news-feed.component.css"],
})
export class NewsFeedComponent implements OnInit {
  items: NewsItem[] = [];
  query = "ASML";
  loading = false;

  constructor(private api: ApiService) {}

  ngOnInit() {
    this.fetch();
  }

  fetch() {
    this.loading = true;
    this.api.searchNews(this.query).subscribe({
      next: (items) => (this.items = items),
      complete: () => (this.loading = false),
    });
  }

  applyFilters(query: string) {
    this.query = query;
    this.fetch();
  }
}
