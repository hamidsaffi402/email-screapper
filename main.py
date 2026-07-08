import os

from dotenv import load_dotenv

from tasks.email_scraping_task import EmailScrapingTask

load_dotenv()


def main():
    query = os.getenv("SEARCH_QUERY", "contact us")
    max_results = int(os.getenv("MAX_RESULTS", "20"))
    output_file = os.getenv("OUTPUT_FILE", "output/emails.csv")

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    task = EmailScrapingTask()
    df = task.execute(query, max_results, output_file)

    print(f"Found {len(df)} unique email(s). Saved to {output_file}")

if __name__ == "__main__":
    main()
