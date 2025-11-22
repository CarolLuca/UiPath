import { HttpClient } from "@angular/common/http";
import { Injectable } from "@angular/core";
import { Observable } from "rxjs";
import { ChatMessage, ChatResponse, NewsItem, Sheet, Workbook } from "../types";

@Injectable({ providedIn: "root" })
export class ApiService {
  private baseUrl = "/api";

  constructor(private http: HttpClient) {}

  listWorkbooks(): Observable<Workbook[]> {
    return this.http.get<Workbook[]>(`${this.baseUrl}/workbooks`);
  }

  createWorkbook(name: string): Observable<Workbook> {
    return this.http.post<Workbook>(`${this.baseUrl}/workbooks`, { name });
  }

  createSheet(workbookId: string, sheetName: string, template: string = "equity_overview") {
    return this.http.post<Sheet>(`${this.baseUrl}/workbooks/${workbookId}/sheets`, { name: sheetName, template });
  }

  getSheet(workbookId: string, sheetName: string): Observable<Sheet> {
    return this.http.get<Sheet>(`${this.baseUrl}/workbooks/${workbookId}/sheets/${sheetName}`);
  }

  writeRange(workbookId: string, sheetName: string, range: string, values: any[][]) {
    return this.http.patch(`${this.baseUrl}/workbooks/${workbookId}/sheets/${sheetName}/range`, { range, values });
  }

  readRange(workbookId: string, sheetName: string, range: string) {
    return this.http.post<{ range: string; values: any[][] }>(
      `${this.baseUrl}/workbooks/${workbookId}/sheets/${sheetName}/read`,
      { range },
    );
  }

  chat(messages: ChatMessage[], conversationId?: string): Observable<ChatResponse> {
    return this.http.post<ChatResponse>(`${this.baseUrl}/chat`, {
      messages,
      conversation_id: conversationId,
      model_config_name: "fast_demo",
    });
  }

  searchNews(query: string): Observable<NewsItem[]> {
    return this.http.get<NewsItem[]>(`${this.baseUrl}/news`, { params: { query, days: 30, limit: 10 } });
  }

  exportWorkbook(workbookId: string): Observable<Blob> {
    return this.http.get(`${this.baseUrl}/workbooks/${workbookId}/export`, { responseType: "blob" });
  }
}
