export interface SheetCellMap {
  [key: string]: { v: any; f?: string | null };
}

export interface Sheet {
  id: string;
  workbook_id: string;
  name: string;
  order: number;
  data: { cells: SheetCellMap };
}

export interface Workbook {
  id: string;
  name: string;
  created_at: string;
  updated_at: string;
  sheets: Sheet[];
}

export interface ChatMessage {
  role: "user" | "assistant";
  content: string;
}

export interface ToolCall {
  name: string;
  arguments: any;
  result?: any;
}

export interface ChatResponse {
  conversation_id: string;
  assistant_message: ChatMessage;
  tool_calls: ToolCall[];
  sources: NewsItem[];
}

export interface NewsItem {
  title: string;
  url: string;
  source: string;
  published_at: string;
  tickers: string[];
  sentiment?: number;
  snippet?: string;
}
