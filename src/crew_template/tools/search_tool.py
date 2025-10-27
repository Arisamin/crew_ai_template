"""Search tool stub for the template.

This module provides a minimal SearchTool class used by example code in the
template. It intentionally performs no network calls—replace the methods
with real implementations when you adapt the template.
"""

from typing import Dict, List


class SearchTool:
    """Stubbed search tool. Replace with a real implementation.

    Methods should return a dict with `results` and `sources` keys by
    convention.
    """

    def search_company_data(self, ticker: str) -> Dict[str, List]:
        """Return an empty, well-documented structure for search results.

        Implementers should return something like:

        {
            "results": [ {"url": "https://...", "title": "...", "metrics": {...}} ],
            "sources": ["https://..."]
        }
        """
        return {"results": [], "sources": []}