from __future__ import annotations

from typing import Any, Dict, List, Optional


def _normalize(value: float | None, low: float, high: float) -> float:
    if value is None:
        return 50.0
    value = max(min(value, high), low)
    return (value - low) / (high - low) * 100


def compute_growth_score(data: Dict[str, Any]) -> float:
    rev = _normalize(data.get("revenue_growth", 0), -0.2, 0.3)
    eps = _normalize(data.get("eps_growth", 0), -0.2, 0.4)
    return 0.6 * rev + 0.4 * eps


def compute_profitability_score(data: Dict[str, Any]) -> float:
    margin = _normalize(data.get("operating_margin", 0), -0.05, 0.35)
    roe = _normalize(data.get("roe", 0), 0, 0.35)
    return 0.5 * margin + 0.5 * roe


def compute_balance_sheet_score(data: Dict[str, Any]) -> float:
    debt_equity = data.get("debt_to_equity")
    debt_score = 100 - _normalize(debt_equity if debt_equity is not None else 1.0, 0, 2.0)
    coverage = _normalize(data.get("interest_coverage", 0), 0, 15)
    cash = _normalize(data.get("cash_to_debt", 0), 0, 1)
    return 0.4 * debt_score + 0.3 * coverage + 0.3 * cash


def compute_sentiment_score(news_items: Optional[List[Dict[str, Any]]] = None, momentum: float | None = None) -> float:
    if news_items:
        avg_sentiment = sum(item.get("sentiment", 0) for item in news_items) / max(len(news_items), 1)
    else:
        avg_sentiment = 0
    sentiment_component = _normalize(avg_sentiment, -1, 1)
    momentum_component = _normalize(momentum or 0, -0.2, 0.2)
    return 0.6 * sentiment_component + 0.4 * momentum_component


def compute_valuation_score(data: Dict[str, Any]) -> float:
    pe = data.get("pe")
    sector_pe = data.get("sector_pe") or 18
    if pe is None:
        return 50.0
    discount = (sector_pe - pe) / sector_pe
    quality = _normalize(data.get("roe", 0), 0, 0.25)
    return 0.6 * _normalize(discount, -1, 1) + 0.4 * quality


def compute_risk_score(data: Dict[str, Any], docs: Optional[List[Dict[str, Any]]] = None) -> float:
    beta = data.get("beta", 1.0)
    size = _normalize(data.get("market_cap", 1e9), 5e8, 1e12)
    doc_penalty = 10 if docs else 0
    beta_score = 100 - _normalize(beta, 0.5, 2.0)
    return max(0.0, 0.6 * beta_score + 0.3 * size + 10 - doc_penalty)


def compute_fos(
    ticker: str,
    fundamentals: Dict[str, Any],
    news_items: Optional[List[Dict[str, Any]]] = None,
    docs: Optional[List[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    growth = compute_growth_score(fundamentals)
    profitability = compute_profitability_score(fundamentals)
    balance = compute_balance_sheet_score(fundamentals)
    sentiment = compute_sentiment_score(news_items, fundamentals.get("price_momentum"))
    valuation = compute_valuation_score(fundamentals)
    risk = compute_risk_score(fundamentals, docs)

    fos = 0.2 * growth + 0.2 * profitability + 0.15 * balance + 0.15 * sentiment + 0.2 * valuation + 0.1 * risk

    return {
        "ticker": ticker,
        "fos": round(fos, 2),
        "growth": round(growth, 2),
        "profitability": round(profitability, 2),
        "balance_sheet": round(balance, 2),
        "sentiment": round(sentiment, 2),
        "valuation": round(valuation, 2),
        "risk": round(risk, 2),
    }

