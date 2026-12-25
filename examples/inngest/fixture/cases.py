"""Synthetic resource requests. Nothing here contacts a provider."""
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ResourceCase:
    provider: str
    merchant: str
    purpose: str
    operation: str
    arguments: dict[str, Any]
    estimate_cents: int
    observed_micros: int
    units: str


# Amounts are arbitrary fictional USD test data, not provider pricing.
CASES = {
    "research-search": ResourceCase(
        "research-search", "Fictional research search", "Find fictional materials research sources",
        "Search API", {"objective": "Find fictional materials sources",
                       "search_queries": ["fictional sample materials"],
                       "advanced_settings": {"max_results": 3}},
        1, 3000, "three fictional search results"),
    "compute-job": ResourceCase(
        "compute-job", "Fictional compute service", "Compute a fictional matrix summary",
        "Deployed Function invocation", {"app": "fictional-analysis", "function": "matrix_summary", "shape": [4, 4]},
        4, 26500, "one fictional compute invocation"),
    "model-inference": ResourceCase(
        "model-inference", "Fictional model service", "Summarize a fictional research note",
        "Chat completion", {"model": "fictional-model", "messages": [{"role": "user", "content": "Summarize sample text."}],
                            "max_tokens": 100},
        1, 625, "one fictional completion"),
    "actor-run": ResourceCase(
        "actor-run", "Fictional batch job service", "Collect fictional inventory observations",
        "Batch job and dataset retrieval", {"job": "fictional-job", "max_items": 3},
        3, 18500, "three fictional dataset rows"),
    "browser-session": ResourceCase(
        "browser-session", "Fictional browser service", "Inspect fictional public documentation",
        "Browser session", {"timeout": 60, "keepAlive": False, "page": "https://example.invalid/docs"},
        2, 15000, "one fictional browser session"),
    "web-extraction": ResourceCase(
        "web-extraction", "Fictional extraction service", "Extract fictional documentation in Markdown",
        "Scrape", {"url": "https://example.invalid/docs", "formats": ["markdown"]},
        1, 3500, "one fictional scraped page"),
    "search-content": ResourceCase(
        "search-content", "Fictional content search", "Retrieve fictional source excerpts",
        "Search", {"query": "fictional source excerpts", "numResults": 3,
                   "contents": {"highlights": True}},
        1, 4500, "three fictional search results"),
}
