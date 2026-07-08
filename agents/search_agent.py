from tools.search_tool import search_urls


class SearchAgent:
    """Finds candidate URLs for a given search query."""

    def run(self, query: str, max_results: int) -> list[str]:
        return search_urls(query, max_results)
