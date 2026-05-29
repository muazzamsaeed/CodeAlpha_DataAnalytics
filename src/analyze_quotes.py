from collections import Counter
from csv import DictReader
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "quotes_dataset.csv"
OUTPUT_DIR = BASE_DIR / "output"


def read_quotes():
    with DATA_PATH.open(newline="", encoding="utf-8") as file:
        return list(DictReader(file))


def create_bar_chart(title, data, filename, color="#2563eb"):
    labels = list(data.keys())
    values = list(data.values())
    max_value = max(values) if values else 1

    width = 900
    height = 520
    margin_left = 85
    margin_bottom = 120
    chart_width = width - margin_left - 50
    chart_height = height - 125 - margin_bottom
    bar_gap = 14
    bar_width = max(28, (chart_width - bar_gap * (len(labels) - 1)) / len(labels))

    bars = []
    for index, (label, value) in enumerate(zip(labels, values)):
        bar_height = (value / max_value) * chart_height
        x = margin_left + index * (bar_width + bar_gap)
        y = height - margin_bottom - bar_height
        label_x = x + bar_width / 2
        bars.append(
            f"""
            <rect x="{x:.1f}" y="{y:.1f}" width="{bar_width:.1f}" height="{bar_height:.1f}" fill="{color}" rx="4" />
            <text x="{label_x:.1f}" y="{y - 9:.1f}" text-anchor="middle" font-size="14" fill="#111827">{value}</text>
            <text x="{label_x:.1f}" y="{height - 72}" text-anchor="middle" font-size="13" fill="#374151" transform="rotate(-28 {label_x:.1f} {height - 72})">{label}</text>
            """
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
    <rect width="100%" height="100%" fill="#ffffff" />
    <text x="{width / 2}" y="42" text-anchor="middle" font-size="26" font-family="Arial" font-weight="700" fill="#111827">{title}</text>
    <line x1="{margin_left}" y1="{height - margin_bottom}" x2="{width - 35}" y2="{height - margin_bottom}" stroke="#9ca3af" />
    <line x1="{margin_left}" y1="75" x2="{margin_left}" y2="{height - margin_bottom}" stroke="#9ca3af" />
    {"".join(bars)}
    </svg>"""

    (OUTPUT_DIR / filename).write_text(svg, encoding="utf-8")


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            "Dataset not found. Run this first: python src/scrape_quotes.py"
        )

    rows = read_quotes()
    author_counts = Counter(row["author"] for row in rows)
    tag_counts = Counter(
        tag.strip()
        for row in rows
        for tag in row["tags"].split(",")
        if tag.strip()
    )
    page_counts = Counter(row["page"] for row in rows)
    lengths = [int(row["quote_length"]) for row in rows]

    top_authors = dict(author_counts.most_common(10))
    top_tags = dict(tag_counts.most_common(10))
    quotes_by_page = dict(sorted(page_counts.items(), key=lambda item: int(item[0])))

    create_bar_chart("Top Authors by Number of Quotes", top_authors, "top_quote_authors.svg", "#2563eb")
    create_bar_chart("Most Common Quote Tags", top_tags, "top_quote_tags.svg", "#059669")
    create_bar_chart("Quotes Collected per Page", quotes_by_page, "quotes_by_page.svg", "#dc2626")

    most_common_author, most_common_author_count = author_counts.most_common(1)[0]
    most_common_tag, most_common_tag_count = tag_counts.most_common(1)[0]

    report = f"""
WEB SCRAPING DATASET SUMMARY REPORT

Source Website: https://quotes.toscrape.com/
Total Records Collected: {len(rows)}
Unique Authors: {len(author_counts)}
Unique Tags: {len(tag_counts)}
Average Quote Length: {sum(lengths) / len(lengths):.1f} characters
Longest Quote Length: {max(lengths)} characters
Shortest Quote Length: {min(lengths)} characters

Most Quoted Author: {most_common_author} ({most_common_author_count} quotes)
Most Common Tag: {most_common_tag} ({most_common_tag_count} quotes)

Dataset Columns:
1. page
2. quote
3. author
4. tags
5. tag_count
6. quote_length

Conclusion:
This project demonstrates how BeautifulSoup can navigate HTML pages, extract structured information,
follow pagination links, and create a custom dataset for analysis.
""".strip()

    (OUTPUT_DIR / "web_scraping_report.txt").write_text(report, encoding="utf-8")
    print(report)
    print()
    print(f"Charts and report saved in: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
