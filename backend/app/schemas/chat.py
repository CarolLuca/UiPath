from typing import Any, Dict, List, Optional

from pydantic import BaseModel


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    conversation_id: Optional[str] = None
    messages: List[ChatMessage]
    model_config_name: str = "fast_demo"


class ToolCall(BaseModel):
    name: str
    arguments: Dict[str, Any]
    result: Dict[str, Any] | List[Dict[str, Any]] | None = None


class ChatResponse(BaseModel):
    conversation_id: str
    assistant_message: ChatMessage
    tool_calls: List[ToolCall] = []
    sources: List[Dict[str, Any]] = []

