"""Enhanced finance helper for fetching fundamentals from multiple sources.

This module uses both the `yfinance` package and web search to gather financial
data from multiple sources. The data is merged and returned with citations.

Returned dict keys (best-effort):
- ticker
- shortName
- sector
- marketCap
- trailingEPS
- revenue
- netIncome
- freeCashFlow
- peRatio
- evEbitda
- recentNews (list)
- sources (list of URLs)
- websearch_data (additional data found via search)
"""

from typing import Dict, Any, List, Union
from .search_tool import SearchTool

try:
    import yfinance as yf
    HAS_YFINANCE = True
except Exception:
    HAS_YFINANCE = False

# Initialize search tool
search_tool = SearchTool()


def get_fundamentals(ticker: str) -> Dict[str, Any]:
    """Return a best-effort dictionary of fundamentals for `ticker`.

    If `yfinance` is available, use it to fetch financials and key metrics.
    Otherwise, return a small stub that downstream agents can still read.
    """
    ticker = ticker.upper()
    sources = []
    yf_url = f"https://finance.yahoo.com/quote/{ticker}"  # always available
    sources.append(yf_url)
    sec_url = None
    # Try to guess SEC CIK for US stocks
    if ticker.isalpha() and len(ticker) <= 5:
        sec_url = f"https://www.sec.gov/edgar/browse/?CIK={ticker}&owner=exclude"
        sources.append(sec_url)

    # Initialize result dict with empty values
    result = {
        "ticker": ticker,
        "shortName": f"{ticker} Inc.",
        "sector": "Unknown",
        "marketCap": None,
        "trailingEPS": None,
        "peRatio": None,
        "revenue": None,
        "netIncome": None,
        "freeCashFlow": None,
        "evEbitda": None,
        "annuals": {},
        "quarterlies": {},
        "recentNews": [],
        "sources": sources,
        "websearch_data": {}
    }

    # 1. Get data from yfinance if available
    if HAS_YFINANCE:
        try:
            tk = yf.Ticker(ticker)
            info = tk.info if hasattr(tk, 'info') else {}
            
            # Update basic metrics
            result.update({
                "shortName": info.get('shortName') or info.get('longName'),
                "sector": info.get('sector'),
                "marketCap": info.get('marketCap'),
                "trailingEPS": info.get('trailingEps'),
                "peRatio": info.get('trailingPE') or info.get('forwardPE'),
                "evEbitda": info.get('enterpriseToEbitda'),
                "freeCashFlow": info.get('freeCashflow') or info.get('freeCashFlow'),
            })

            # Extract recent financials (annual and quarterly)
            if hasattr(tk, 'financials') and not tk.financials.empty:
                for col in tk.financials.columns:
                    result['annuals'][str(col.year)] = {
                        "revenue": tk.financials.loc['Total Revenue', col] if 'Total Revenue' in tk.financials.index else tk.financials.loc['Revenue', col] if 'Revenue' in tk.financials.index else None,
                        "netIncome": tk.financials.loc['Net Income', col] if 'Net Income' in tk.financials.index else None,
                    }

            if hasattr(tk, 'quarterly_financials') and not tk.quarterly_financials.empty:
                for col in tk.quarterly_financials.columns:
                    result['quarterlies'][str(col)] = {
                        "revenue": tk.quarterly_financials.loc['Total Revenue', col] if 'Total Revenue' in tk.quarterly_financials.index else tk.quarterly_financials.loc['Revenue', col] if 'Revenue' in tk.quarterly_financials.index else None,
                        "netIncome": tk.quarterly_financials.loc['Net Income', col] if 'Net Income' in tk.quarterly_financials.index else None,
                    }            # Get news headlines
            if hasattr(tk, 'news'):
                result['recentNews'] = tk.news[:5] if isinstance(tk.news, list) else []

        except Exception as e:
            print(f"yfinance error: {str(e)}")

    # 2. Get additional data from web search
    try:
        search_results = search_tool.search_company_data(ticker)
        result['websearch_data'] = search_results.get('results', [])
        result['sources'].extend(search_results.get('sources', []))
    except Exception as e:
        print(f"Web search error: {str(e)}")

    # 3. Return merged data with all sources
    return result
