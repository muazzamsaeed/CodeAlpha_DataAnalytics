# Web Scraping and Data Analysis Project

This project uses Python, BeautifulSoup, and Requests to collect data from a public website and create a custom dataset for analysis.

## Project Objective

The objective is to demonstrate how data can be extracted from web pages, cleaned into a structured CSV dataset, and analyzed to find useful patterns.

## Website Used

Source website:

```text
https://quotes.toscrape.com/
```

This website is designed for practicing web scraping. It contains quotes, authors, tags, and pagination links.

## Tools Used

- Python
- BeautifulSoup
- Requests
- CSV
- HTML inspection

## Project Structure

```text
web-scraping-data-analysis/
├── data/
│   ├── quotes_dataset.csv
│   └── sales_data.csv
├── output/
│   └── generated charts and reports
├── src/
│   ├── scrape_quotes.py
│   ├── analyze_quotes.py
│   └── analyze_sales.py
├── DEMONSTRATION_GUIDE.md
├── requirements.txt
└── README.md
```

## How To Run

Install libraries:

```bash
python -m pip install -r requirements.txt
```

Scrape the website and create the dataset:

```bash
python src/scrape_quotes.py
```

Analyze the scraped dataset:

```bash
python src/analyze_quotes.py
```

Generate Task 2 EDA and Task 3 visualization portfolio:

```bash
python src/eda_quotes.py
```

## Dataset Created

The scraper creates:

```text
data/quotes_dataset.csv
```

Columns:

- `page`: page number where the quote was found
- `quote`: extracted quote text
- `author`: quote author
- `tags`: quote topics/tags
- `tag_count`: number of tags attached to the quote
- `quote_length`: quote length in characters

## HTML Structure Used

The scraper reads these HTML elements:

- `.quote`: each quote block
- `.text`: quote text
- `.author`: author name
- `.tags .tag`: quote tags
- `li.next a`: link to the next page

## Output Files

After analysis, the `output` folder contains:

- `top_quote_authors.svg`
- `top_quote_tags.svg`
- `quotes_by_page.svg`
- `web_scraping_report.txt`
- `task2_eda_report.md`
- `quote_length_distribution.svg`
- `tag_count_distribution.svg`
- `task3_visualization_story.md`
- `task3_dashboard.html`

## Main Questions Answered

1. How many quote records were collected?
2. Which authors appear most often?
3. Which tags are most common?
4. How many quotes were collected from each page?
5. What is the average quote length?

## Task 2: Exploratory Data Analysis

Task 2 is completed in:

```text
output/task2_eda_report.md
```

It includes:

- meaningful questions before analysis
- dataset variables and data types
- summary statistics
- trends, patterns, and anomalies
- hypotheses and assumptions
- data quality issues

## Task 3: Data Visualization

Task 3 is completed using SVG charts and an HTML dashboard:

```text
output/task3_dashboard.html
output/task3_visualization_story.md
```

The visualization portfolio includes charts for top authors, top tags, quotes per page, quote length distribution, and tag count distribution.

## Conclusion

This project demonstrates web scraping, HTML parsing, pagination handling, custom dataset creation, and basic data analysis.
