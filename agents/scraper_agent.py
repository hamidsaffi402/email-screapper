from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlparse

from tools.fetch_tool import fetch_html

CONTACT_PATHS = ["contact", "contact-us", "kontakt", "impressum", "about-us", "about"]
MAX_WORKERS = 20


class ScraperAgent:
    """Fetches HTML for a list of URLs plus each domain's common contact pages, skipping failures."""

    def run(self, urls: list[str]) -> dict[str, str]:
        candidates = list(dict.fromkeys(urls))
        checked_domains = set()

        for url in urls:
            parsed = urlparse(url)
            domain_root = f"{parsed.scheme}://{parsed.netloc}"
            if domain_root in checked_domains:
                continue
            checked_domains.add(domain_root)
            candidates.extend(f"{domain_root}/{path}" for path in CONTACT_PATHS)

        pages = {}
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            future_to_url = {executor.submit(fetch_html, url): url for url in candidates}
            for future in as_completed(future_to_url):
                html = future.result()
                if html:
                    pages[future_to_url[future]] = html

        return pages
