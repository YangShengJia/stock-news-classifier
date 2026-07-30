"""Command-line entry point."""

from .classifier import classify_news
from .scraper import scrape_news


def main() -> None:
    """Scrape and classify stock news."""
    for article in scrape_news():
        article["category"] = classify_news(article.get("title", ""))
        print(article)


if __name__ == "__main__":
    main()
