import requests
from fake_useragent import UserAgent

_ua = UserAgent()


def fetch_html(url: str, timeout: int = 10) -> str | None:
    """Fetch a page's HTML. Returns None if the request fails."""
    try:
        response = requests.get(
            url,
            headers={"User-Agent": _ua.random},
            timeout=timeout,
        )
        response.raise_for_status()
        return response.text
    except requests.RequestException:
        return None
