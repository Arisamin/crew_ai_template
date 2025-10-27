"""Finance helper stub for the template.

This module contains a minimal `get_fundamentals` function that returns a
consistent, documented structure. Replace the implementation with real
fetching logic (yfinance, SEC, web scraping, etc.) when you populate the
template for a specific project.
"""

from typing import Dict, Any


def get_fundamentals(ticker: str | None) -> Dict[str, Any]:
    """Return a minimal placeholder fundamentals dict.

    The returned shape should be treated as the canonical contract for agents
    in the template. Implementors can expand the structure.

    Note: This stub intentionally contains NO network calls.
    """
    t = (ticker or "TICKER").upper() if ticker else "TICKER"
    return {
        "ticker": t,
        "shortName": f"{t} Inc.",
        "sector": None,
        "marketCap": None,
        "trailingEPS": None,
        "peRatio": None,
        "annuals": {},
        "quarterlies": {},
        "recentNews": [],
        "sources": [],
    }
