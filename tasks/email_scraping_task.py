import pandas as pd

from agents.extractor_agent import ExtractorAgent
from agents.scraper_agent import ScraperAgent
from agents.search_agent import SearchAgent


class EmailScrapingTask:
    """Runs the search -> scrape -> extract pipeline and saves results to CSV."""

    def __init__(self):
        self.search_agent = SearchAgent()
        self.scraper_agent = ScraperAgent()
        self.extractor_agent = ExtractorAgent()

    def execute(self, query: str, max_results: int, output_file: str) -> pd.DataFrame:
        urls = self.search_agent.run(query, max_results)
        pages = self.scraper_agent.run(urls)
        results = self.extractor_agent.run(pages)

        df = pd.DataFrame(results, columns=["email", "source"]).drop_duplicates(subset="email")
        df.to_csv(output_file, index=False)
        return df
