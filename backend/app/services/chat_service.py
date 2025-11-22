import re
import uuid
from typing import List

from app.schemas.chat import ChatMessage, ChatRequest, ChatResponse, ToolCall
from app.services import data_providers, fos_service, workbook_service
from app.db import session_scope
from app.models import Workbook


def _extract_ticker(text: str) -> str:
    matches = re.findall(r"[A-Za-z]{2,5}", text.upper())
    return matches[0] if matches else "ASML"


def handle_chat(request: ChatRequest) -> ChatResponse:
    conversation_id = request.conversation_id or str(uuid.uuid4())
    last_message = request.messages[-1].content if request.messages else ""
    ticker = _extract_ticker(last_message)

    fundamentals = data_providers.search_financial_data(ticker)
    news_items = data_providers.get_news(ticker, days=30, limit=5)
    docs = data_providers.get_official_docs(f"{ticker} Corp", country="RO", limit=2)
    fos = fos_service.compute_fos(ticker, fundamentals, news_items, docs)

    tool_calls: List[ToolCall] = [
        ToolCall(name="search_financial_data", arguments={"ticker": ticker}, result=fundamentals),
        ToolCall(name="get_news", arguments={"query": ticker, "days": 30, "limit": 5}, result=news_items),
        ToolCall(name="get_official_docs", arguments={"entity_name": f"{ticker} Corp", "country": "RO", "limit": 2}, result=docs),
        ToolCall(name="compute_fos", arguments={"ticker": ticker, "fundamentals": fundamentals}, result=fos),
    ]

    sheet_name = f"{ticker}_Overview"
    with session_scope() as db:
        workbook = _get_or_create_default_workbook(db)
        sheet = workbook_service.get_sheet(db, workbook.id, sheet_name)
        if not sheet:
            sheet = workbook_service.create_sheet(db, workbook, sheet_name, template="equity_overview")
        workbook_service.write_sheet_range(
            db,
            sheet,
            "A2:G2",
            [[
                fundamentals.get("ticker", ticker),
                fundamentals.get("company", ticker),
                fundamentals.get("market_cap"),
                fundamentals.get("pe"),
                fundamentals.get("sector"),
                fundamentals.get("country"),
                fos.get("fos"),
            ]],
        )
        workbook_service.write_sheet_range(
            db,
            sheet,
            "B4:B9",
            [
                [fos["growth"]],
                [fos["profitability"]],
                [fos["balance_sheet"]],
                [fos["sentiment"]],
                [fos["valuation"]],
                [fos["risk"]],
            ],
        )

    assistant_text = (
        f"Computed FOS for {ticker}: {fos['fos']}.\n"
        f"Growth {fos['growth']} | Profitability {fos['profitability']} | "
        f"Balance {fos['balance_sheet']} | Sentiment {fos['sentiment']} | "
        f"Valuation {fos['valuation']} | Risk {fos['risk']}.\n"
        f"Updated sheet '{sheet_name}' with metrics and sub-scores."
    )

    return ChatResponse(
        conversation_id=conversation_id,
        assistant_message=ChatMessage(role="assistant", content=assistant_text),
        tool_calls=tool_calls,
        sources=news_items,
    )


def _get_or_create_default_workbook(db) -> Workbook:
    existing = workbook_service.list_workbooks(db)
    if existing:
        return existing[0]
    return workbook_service.create_workbook(db, "Default Workbook")

