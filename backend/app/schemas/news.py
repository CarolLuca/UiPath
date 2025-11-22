from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel


class NewsItem(BaseModel):
    title: str
    url: str
    source: str
    published_at: datetime
    tickers: List[str] = []
    sentiment: Optional[float] = None
    snippet: str | None = None

