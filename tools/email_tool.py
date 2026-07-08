import re

from bs4 import BeautifulSoup
from email_validator import EmailNotValidError, validate_email

_EMAIL_PATTERN = re.compile(r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}")


def extract_emails(html: str) -> set[str]:
    """Pull visible text and mailto: links from HTML, then return the set of valid emails found."""
    soup = BeautifulSoup(html, "lxml")

    candidates = set(_EMAIL_PATTERN.findall(soup.get_text(" ")))
    for link in soup.select("a[href^='mailto:']"):
        address = link["href"].split("mailto:", 1)[1].split("?", 1)[0]
        candidates.add(address)

    valid = set()
    for address in candidates:
        try:
            valid.add(validate_email(address, check_deliverability=False).normalized)
        except EmailNotValidError:
            continue
    return valid
