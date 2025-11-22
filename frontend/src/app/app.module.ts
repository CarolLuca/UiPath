import { NgModule } from "@angular/core";
import { BrowserModule } from "@angular/platform-browser";
import { FormsModule, ReactiveFormsModule } from "@angular/forms";
import { HttpClientModule } from "@angular/common/http";
import { RouterModule, Routes } from "@angular/router";

import { AppComponent } from "./app.component";
import { WorkspaceComponent } from "./workspace/workspace.component";
import { ChatComponent } from "./chat/chat.component";
import { SheetComponent } from "./sheet/sheet.component";
import { SourcesPanelComponent } from "./sources/sources-panel.component";
import { FosPanelComponent } from "./fos/fos-panel.component";
import { NewsFeedComponent } from "./news/news-feed.component";
import { NewsFiltersComponent } from "./news/news-filters.component";
import { ModelConfigComponent } from "./settings/model-config.component";

const routes: Routes = [
  { path: "", redirectTo: "/workspace", pathMatch: "full" },
  { path: "workspace", component: WorkspaceComponent },
  { path: "news", component: NewsFeedComponent },
  { path: "settings", component: ModelConfigComponent },
];

@NgModule({
  declarations: [
    AppComponent,
    WorkspaceComponent,
    ChatComponent,
    SheetComponent,
    SourcesPanelComponent,
    FosPanelComponent,
    NewsFeedComponent,
    NewsFiltersComponent,
    ModelConfigComponent,
  ],
  imports: [BrowserModule, FormsModule, ReactiveFormsModule, HttpClientModule, RouterModule.forRoot(routes)],
  providers: [],
  bootstrap: [AppComponent],
})
export class AppModule {}
