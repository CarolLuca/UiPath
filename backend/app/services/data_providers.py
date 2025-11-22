from datetime import datetime
from typing import Any, Dict


def get_equity_overview(ticker: str) -> Dict[str, Any]:
    """Stub data provider for EU equities. Replace with real scrapers."""
    sample = {
        "ASML": {
            "ticker": "ASML",
            "company": "ASML Holding N.V.",
            "market_cap": 380_000_000_000,
            "pe": 45.2,
            "eps": 13.5,
            "revenue_growth": 0.18,
            "eps_growth": 0.22,
            "operating_margin": 0.35,
            "roe": 0.47,
            "debt_to_equity": 0.4,
            "interest_coverage": 25,
            "cash_to_debt": 0.9,
            "price_momentum": 0.12,
            "sector": "Semiconductors",
            "country": "NL",
            "beta": 1.1,
            "sector_pe": 32.0,
        },
        "LVMH": {
            "ticker": "LVMH",
            "company": "LVMH Moet Hennessy Louis Vuitton",
            "market_cap": 420_000_000_000,
            "pe": 24.1,
            "eps": 23.3,
            "revenue_growth": 0.09,
            "eps_growth": 0.12,
            "operating_margin": 0.29,
            "roe": 0.21,
            "debt_to_equity": 0.6,
            "interest_coverage": 15,
            "cash_to_debt": 0.45,
            "price_momentum": 0.04,
            "sector": "Luxury Goods",
            "country": "FR",
            "beta": 0.9,
            "sector_pe": 28.0,
        },
    }
    return sample.get(ticker.upper(), {"ticker": ticker, "company": ticker, "market_cap": None})


def search_financial_data(ticker: str) -> Dict[str, Any]:
    # In v1 this is just an alias for the stub; plug in multiple providers later.
    return get_equity_overview(ticker)


def get_news(query: str, days: int = 30, limit: int = 10) -> Dict[str, Any]:
    now = datetime.utcnow()
    return [
        {
            "title": f"{query} hits product milestone",
            "url": f"https://news.local/{query.lower()}-milestone",
            "source": "MockWire",
            "published_at": now,
            "tickers": [query.upper()],
            "sentiment": 0.4,
            "snippet": f"Positive momentum around {query}.",
        }
        for _ in range(min(limit, 3))
    ]


def get_official_docs(entity_name: str, country: str = "RO", limit: int = 5) -> Dict[str, Any]:
    return [
        {
            "id": f"{entity_name}-{idx}",
            "entity_name": entity_name,
            "country": country,
            "date": "2024-01-10",
            "doc_type": "notice",
            "url": f"https://docs.local/{entity_name}/{idx}",
            "text_excerpt": "No red flags detected in this stub.",
        }
        for idx in range(1, min(limit, 2) + 1)
    ]

