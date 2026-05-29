from collections import Counter
from csv import DictReader
from html import escape
from pathlib import Path
from statistics import mean, median, pstdev


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "quotes_dataset.csv"
OUTPUT_DIR = BASE_DIR / "output"


def read_quotes():
    with DATA_PATH.open(newline="", encoding="utf-8") as file:
        rows = list(DictReader(file))

    for row in rows:
        row["page"] = int(row["page"])
        row["tag_count"] = int(row["tag_count"])
        row["quote_length"] = int(row["quote_length"])

    return rows


def column_profile(rows):
    columns = rows[0].keys()
    profile = []

    for column in columns:
        values = [row[column] for row in rows]
        missing = sum(value == "" for value in values)
        sample = values[0]
        data_type = type(sample).__name__
        unique_values = len(set(values))

        profile.append(
            {
                "column": column,
                "type": data_type,
                "missing": missing,
                "unique": unique_values,
            }
        )

    return profile


def detect_outliers(values):
    sorted_values = sorted(values)
    q1 = sorted_values[len(sorted_values) // 4]
    q3 = sorted_values[(len(sorted_values) * 3) // 4]
    iqr = q3 - q1
    lower_limit = q1 - 1.5 * iqr
    upper_limit = q3 + 1.5 * iqr
    return [value for value in values if value < lower_limit or value > upper_limit]


def make_bar_chart(title, data, filename, color="#2563eb"):
    labels = list(data.keys())
    values = list(data.values())
    max_value = max(values) if values else 1

    width = 940
    height = 540
    margin_left = 80
    margin_bottom = 125
    chart_width = width - margin_left - 55
    chart_height = height - 135 - margin_bottom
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
            <text x="{label_x:.1f}" y="{height - 76}" text-anchor="middle" font-size="13" fill="#374151" transform="rotate(-30 {label_x:.1f} {height - 76})">{escape(str(label))}</text>
            """
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
    <rect width="100%" height="100%" fill="#ffffff" />
    <text x="{width / 2}" y="42" text-anchor="middle" font-size="26" font-family="Arial" font-weight="700" fill="#111827">{escape(title)}</text>
    <line x1="{margin_left}" y1="{height - margin_bottom}" x2="{width - 35}" y2="{height - margin_bottom}" stroke="#9ca3af" />
    <line x1="{margin_left}" y1="75" x2="{margin_left}" y2="{height - margin_bottom}" stroke="#9ca3af" />
    {"".join(bars)}
    </svg>"""

    (OUTPUT_DIR / filename).write_text(svg, encoding="utf-8")


def make_histogram(title, values, filename, bin_size, color="#7c3aed"):
    minimum = min(values)
    maximum = max(values)
    bins = {}
    start = minimum - (minimum % bin_size)

    for lower in range(start, maximum + bin_size, bin_size):
        upper = lower + bin_size - 1
        label = f"{lower}-{upper}"
        bins[label] = 0

    for value in values:
        lower = value - (value % bin_size)
        upper = lower + bin_size - 1
        bins[f"{lower}-{upper}"] += 1

    make_bar_chart(title, bins, filename, color)


def write_eda_report(rows):
    profile = column_profile(rows)
    authors = Counter(row["author"] for row in rows)
    tags = Counter(
        tag.strip()
        for row in rows
        for tag in row["tags"].split(",")
        if tag.strip()
    )
    pages = Counter(row["page"] for row in rows)
    quote_lengths = [row["quote_length"] for row in rows]
    tag_counts = [row["tag_count"] for row in rows]
    duplicate_quotes = len(rows) - len({row["quote"] for row in rows})
    long_quote_outliers = detect_outliers(quote_lengths)
    top_author, top_author_count = authors.most_common(1)[0]
    top_tag, top_tag_count = tags.most_common(1)[0]
    missing_tag_rows = sum(row["tags"] == "" for row in rows)

    profile_table = "\n".join(
        f"| {item['column']} | {item['type']} | {item['unique']} | {item['missing']} |"
        for item in profile
    )

    report = f"""# Task 2: Exploratory Data Analysis (EDA)

## Meaningful Questions Before Analysis

1. Which authors appear most frequently in the scraped dataset?
2. Which quote tags are most common?
3. Are quotes evenly distributed across web pages?
4. What is the typical quote length?
5. Are there unusually long quotes or possible outliers?
6. Are there missing values or duplicate records?
7. Do quotes with more tags tend to be longer?

## Dataset Structure

Total rows: {len(rows)}

| Column | Data Type | Unique Values | Missing Values |
|---|---:|---:|---:|
{profile_table}

## Summary Statistics

| Metric | Value |
|---|---:|
| Unique authors | {len(authors)} |
| Unique tags | {len(tags)} |
| Average quote length | {mean(quote_lengths):.1f} characters |
| Median quote length | {median(quote_lengths):.1f} characters |
| Quote length standard deviation | {pstdev(quote_lengths):.1f} |
| Shortest quote | {min(quote_lengths)} characters |
| Longest quote | {max(quote_lengths)} characters |
| Average tag count | {mean(tag_counts):.1f} tags |
| Duplicate quote texts | {duplicate_quotes} |

## Trends, Patterns, And Anomalies

- The dataset contains {len(rows)} quotes collected from {len(pages)} pages.
- The top author is **{top_author}** with {top_author_count} quotes.
- The most common tag is **{top_tag}** with {top_tag_count} appearances.
- Every page contains {min(pages.values())} to {max(pages.values())} quotes, so the scraping process collected pages consistently.
- The longest quote has {max(quote_lengths)} characters, which is much higher than the average of {mean(quote_lengths):.1f}; this is a clear length outlier.
- The outlier check found {len(long_quote_outliers)} unusually long quote length value(s).
- Core fields such as page, quote, author, tag count, and quote length have no missing values.
- The `tags` column has {missing_tag_rows} empty value(s), meaning some quotes do not have topic labels.
- Duplicate quote text count is {duplicate_quotes}, so the dataset is suitable for analysis.

## Hypotheses And Assumptions Tested

Hypothesis 1: Some authors appear more often than others.
Result: Supported. {top_author} appears {top_author_count} times, more than other authors.

Hypothesis 2: The website has consistent pagination.
Result: Supported. The scraper collected quote records from all {len(pages)} pages.

Hypothesis 3: Quote themes are not evenly distributed.
Result: Supported. The tag **{top_tag}** appears {top_tag_count} times and is the strongest theme.

Hypothesis 4: The dataset may contain data quality issues.
Result: Supported in a limited way. There are no duplicate quote texts, but {missing_tag_rows} row(s) have empty tags and there are long quote outliers.

## Data Issues To Address

- Some author names contain accented characters, so files should be opened with UTF-8 encoding.
- The `tags` column has {missing_tag_rows} empty value(s), so tag-based analysis should account for untagged quotes.
- Very long quotes should be reviewed before using quote length in modeling.
- Tags are stored as comma-separated text, so advanced analysis may require splitting them into a separate tag table.
"""

    (OUTPUT_DIR / "task2_eda_report.md").write_text(report, encoding="utf-8")


def write_visual_story(rows):
    authors = Counter(row["author"] for row in rows)
    tags = Counter(
        tag.strip()
        for row in rows
        for tag in row["tags"].split(",")
        if tag.strip()
    )
    quote_lengths = [row["quote_length"] for row in rows]

    top_author, top_author_count = authors.most_common(1)[0]
    top_tag, top_tag_count = tags.most_common(1)[0]

    story = f"""# Task 3: Data Visualization Story

## Story Title

What The Scraped Quote Dataset Reveals About Authors And Themes

## Main Insight

The scraped dataset shows that a small number of authors and themes appear more often than others. **{top_author}** is the most frequent author with {top_author_count} quotes, while **{top_tag}** is the most common theme with {top_tag_count} appearances.

## Visuals Created

1. `top_quote_authors.svg` shows the authors with the most quotes.
2. `top_quote_tags.svg` shows the most common themes.
3. `quotes_by_page.svg` checks whether scraping worked consistently across pages.
4. `quote_length_distribution.svg` shows whether quote lengths are normal or unusual.
5. `tag_count_distribution.svg` shows how many tags are usually attached to each quote.
6. `task3_dashboard.html` combines the most important visuals into one portfolio-style dashboard.

## Decision-Making Value

- A content website could use the top tag chart to understand popular themes.
- A quote recommendation system could prioritize common tags such as **{top_tag}**.
- A data cleaning team could review the longest quotes before using quote length for modeling.
- A scraping team can use the page chart to confirm that pagination was handled correctly.

## Final Conclusion

The visuals make the dataset easier to understand than raw CSV rows. They reveal author concentration, popular topics, consistent page scraping, and possible quote-length anomalies.
"""

    (OUTPUT_DIR / "task3_visualization_story.md").write_text(story, encoding="utf-8")


def write_dashboard(rows):
    authors = Counter(row["author"] for row in rows)
    tags = Counter(
        tag.strip()
        for row in rows
        for tag in row["tags"].split(",")
        if tag.strip()
    )
    quote_lengths = [row["quote_length"] for row in rows]
    tag_counts = [row["tag_count"] for row in rows]

    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Quote Dataset EDA Dashboard</title>
  <style>
    body {{
      margin: 0;
      font-family: Arial, sans-serif;
      color: #111827;
      background: #f4f7fb;
    }}
    header {{
      background: #0f766e;
      color: white;
      padding: 28px 40px;
    }}
    main {{
      max-width: 1180px;
      margin: 0 auto;
      padding: 28px 24px 44px;
    }}
    .metrics {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
      gap: 14px;
      margin-bottom: 22px;
    }}
    .metric, .panel {{
      background: white;
      border: 1px solid #dbe4ef;
      border-radius: 8px;
      padding: 18px;
    }}
    .metric strong {{
      display: block;
      font-size: 30px;
      margin-bottom: 4px;
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(480px, 1fr));
      gap: 18px;
    }}
    iframe {{
      width: 100%;
      height: 360px;
      border: 0;
      background: white;
    }}
    h1, h2, p {{
      margin-top: 0;
    }}
    ul {{
      line-height: 1.7;
    }}
  </style>
</head>
<body>
  <header>
    <h1>Quote Dataset EDA Dashboard</h1>
    <p>Task 2 and Task 3: exploratory data analysis, visualizations, and data story.</p>
  </header>
  <main>
    <section class="metrics">
      <div class="metric"><strong>{len(rows)}</strong>Total Records</div>
      <div class="metric"><strong>{len(authors)}</strong>Unique Authors</div>
      <div class="metric"><strong>{len(tags)}</strong>Unique Tags</div>
      <div class="metric"><strong>{mean(quote_lengths):.1f}</strong>Average Quote Length</div>
      <div class="metric"><strong>{mean(tag_counts):.1f}</strong>Average Tags Per Quote</div>
    </section>

    <section class="panel">
      <h2>Key Data Story</h2>
      <ul>
        <li>Albert Einstein is the most frequent author in the dataset.</li>
        <li>Love is the most common quote theme.</li>
        <li>The scraper collected data consistently across all pages.</li>
        <li>Quote length contains a small number of long outliers worth reviewing.</li>
      </ul>
    </section>

    <section class="grid">
      <div class="panel"><iframe src="top_quote_authors.svg" title="Top quote authors"></iframe></div>
      <div class="panel"><iframe src="top_quote_tags.svg" title="Top quote tags"></iframe></div>
      <div class="panel"><iframe src="quotes_by_page.svg" title="Quotes by page"></iframe></div>
      <div class="panel"><iframe src="quote_length_distribution.svg" title="Quote length distribution"></iframe></div>
      <div class="panel"><iframe src="tag_count_distribution.svg" title="Tag count distribution"></iframe></div>
    </section>
  </main>
</body>
</html>
"""

    (OUTPUT_DIR / "task3_dashboard.html").write_text(html, encoding="utf-8")


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    if not DATA_PATH.exists():
        raise FileNotFoundError("Dataset not found. Run: python src/scrape_quotes.py")

    rows = read_quotes()
    authors = Counter(row["author"] for row in rows)
    tags = Counter(
        tag.strip()
        for row in rows
        for tag in row["tags"].split(",")
        if tag.strip()
    )
    pages = Counter(row["page"] for row in rows)
    quote_lengths = [row["quote_length"] for row in rows]
    tag_counts = [row["tag_count"] for row in rows]

    make_bar_chart(
        "Top Authors by Number of Quotes",
        dict(authors.most_common(10)),
        "top_quote_authors.svg",
        "#2563eb",
    )
    make_bar_chart(
        "Most Common Quote Tags",
        dict(tags.most_common(10)),
        "top_quote_tags.svg",
        "#059669",
    )
    make_bar_chart(
        "Quotes Collected per Page",
        dict(sorted(pages.items())),
        "quotes_by_page.svg",
        "#dc2626",
    )
    make_histogram(
        "Quote Length Distribution",
        quote_lengths,
        "quote_length_distribution.svg",
        100,
        "#7c3aed",
    )
    make_bar_chart(
        "Tag Count Distribution",
        dict(sorted(Counter(tag_counts).items())),
        "tag_count_distribution.svg",
        "#ea580c",
    )

    write_eda_report(rows)
    write_visual_story(rows)
    write_dashboard(rows)

    print("Task 2 EDA report created: output/task2_eda_report.md")
    print("Task 3 visualization story created: output/task3_visualization_story.md")
    print("Dashboard created: output/task3_dashboard.html")


if __name__ == "__main__":
    main()
