from tools.email_tool import extract_emails


class ExtractorAgent:
    """Extracts valid emails from a set of fetched pages, keeping track of the source URL."""

    def run(self, pages: dict[str, str]) -> list[dict[str, str]]:
        results = []
        for url, html in pages.items():
            for email in extract_emails(html):
                results.append({"email": email, "source": url})
        return results
