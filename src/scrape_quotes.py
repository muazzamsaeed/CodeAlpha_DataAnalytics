from csv import DictWriter
from pathlib import Path
from time import sleep
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_PATH = DATA_DIR / "quotes_dataset.csv"
START_URL = "https://quotes.toscrape.com/"


def clean_text(value):
    replacements = {
        "\u201c": '"',
        "\u201d": '"',
        "\u2018": "'",
        "\u2019": "'",
    }
    for old, new in replacements.items():
        value = value.replace(old, new)
    return value


def scrape_quotes():
    DATA_DIR.mkdir(exist_ok=True)

    session = requests.Session()
    session.headers.update(
        {
            "User-Agent": "EducationalDataAnalysisProject/1.0",
        }
    )

    quotes = []
    page_url = START_URL
    page_number = 1

    while page_url:
        print(f"Scraping page {page_number}: {page_url}")
        response = session.get(page_url, timeout=20)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        quote_cards = soup.select(".quote")

        for card in quote_cards:
            text = clean_text(card.select_one(".text").get_text(strip=True))
            author = clean_text(card.select_one(".author").get_text(strip=True))
            tags = [tag.get_text(strip=True) for tag in card.select(".tags .tag")]

            quotes.append(
                {
                    "page": page_number,
                    "quote": text,
                    "author": author,
                    "tags": ", ".join(tags),
                    "tag_count": len(tags),
                    "quote_length": len(text),
                }
            )

        next_link = soup.select_one("li.next a")
        page_url = urljoin(page_url, next_link["href"]) if next_link else None
        page_number += 1
        sleep(0.5)

    with OUTPUT_PATH.open("w", newline="", encoding="utf-8") as file:
        writer = DictWriter(
            file,
            fieldnames=["page", "quote", "author", "tags", "tag_count", "quote_length"],
        )
        writer.writeheader()
        writer.writerows(quotes)

    print(f"Saved {len(quotes)} records to {OUTPUT_PATH}")


if __name__ == "__main__":
    scrape_quotes()
