from typing import List, Optional

from fastapi import APIRouter, Query

from app.schemas.news import NewsItem
from app.services import data_providers

router = APIRouter(prefix="/api/news", tags=["news"])


@router.get("", response_model=List[NewsItem])
def search_news(
    query: str = Query(..., description="Company name or ticker"),
    days: int = 7,
    limit: int = 10,
):
    return data_providers.get_news(query=query, days=days, limit=limit)

