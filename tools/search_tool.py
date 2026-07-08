import os

import requests

SERPER_URL = "https://google.serper.dev/search"


def search_urls(query: str, max_results: int = 20) -> list[str]:
    """Find candidate URLs for a query using the Serper.dev Google Search API."""
    api_key = os.getenv("SERPER_API_KEY")
    if not api_key:
        raise RuntimeError("SERPER_API_KEY is not set in the environment")

    urls: list[str] = []
    seen = set()
    page = 1

    while len(urls) < max_results:
        response = requests.post(
            SERPER_URL,
            headers={"X-API-KEY": api_key, "Content-Type": "application/json"},
            json={"q": query, "num": min(max_results, 100), "page": page},
            timeout=10,
        )
        response.raise_for_status()
        organic = response.json().get("organic", [])
        if not organic:
            break

        for result in organic:
            url = result.get("link")
            if url and url not in seen:
                seen.add(url)
                urls.append(url)
                if len(urls) >= max_results:
                    break

        page += 1

    print(f"Found {len(urls)} websites")
    return urls