import { Component, EventEmitter, Input, Output } from "@angular/core";
import { ApiService } from "../shared/services/api.service";
import { ChatMessage, ChatResponse } from "../shared/types";

@Component({
  selector: "app-chat",
  templateUrl: "./chat.component.html",
  styleUrls: ["./chat.component.css"],
})
export class ChatComponent {
  @Input() workbookId?: string;
  @Input() sheetName?: string;
  @Output() responded = new EventEmitter<ChatResponse>();

  messages: ChatMessage[] = [
    { role: "assistant", content: "Ask me about an EU equity and I'll build the sheet + FOS." },
  ];
  conversationId?: string;
  draft = "";
  sending = false;

  constructor(private api: ApiService) {}

  quickPrompt(prompt: string) {
    this.draft = prompt;
    this.send();
  }

  send() {
    if (!this.draft.trim()) return;
    const userMessage: ChatMessage = { role: "user", content: this.draft.trim() };
    this.messages = [...this.messages, userMessage];
    this.draft = "";
    this.sending = true;
    this.api.chat(this.messages, this.conversationId).subscribe({
      next: (resp) => {
        this.conversationId = resp.conversation_id;
        this.messages = [...this.messages, resp.assistant_message];
        this.responded.emit(resp);
      },
      error: () => {
        this.messages = [...this.messages, { role: "assistant", content: "Something went wrong." }];
      },
      complete: () => (this.sending = false),
    });
  }
}
