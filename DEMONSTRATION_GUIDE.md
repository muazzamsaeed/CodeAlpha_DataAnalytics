# Web Scraping Project Demonstration Guide

Use this guide to explain your project during presentation or submission.

## 1. Project Title

Web Scraping and Data Analysis Using Python BeautifulSoup

## 2. Introduction

This project collects quote data from a public website and converts it into a custom CSV dataset. After scraping, the project analyzes authors, tags, quote lengths, and page-wise collection counts.

## 3. Problem Statement

Many useful datasets are available on public web pages, but the data is often stored inside HTML instead of CSV files. This project solves that problem by extracting useful data from web pages and organizing it into a structured dataset.

## 4. Website Used

The website used is:

```text
https://quotes.toscrape.com/
```

It is a public website made for learning and practicing web scraping.

## 5. Libraries Used

- `requests`: downloads the HTML page
- `BeautifulSoup`: reads and extracts data from HTML
- `csv`: saves the dataset
- `collections.Counter`: analyzes repeated authors and tags
- `pathlib`: manages file paths

## 6. Data Collection Method

The scraper performs these steps:

1. Starts from the first website page.
2. Downloads HTML using `requests`.
3. Parses HTML using `BeautifulSoup`.
4. Finds every quote block using the `.quote` CSS selector.
5. Extracts quote text, author, and tags.
6. Finds the next page link using `li.next a`.
7. Repeats the process until no next page is found.
8. Saves the final dataset as `data/quotes_dataset.csv`.

## 7. Dataset Columns

- `page`: source page number
- `quote`: quote text
- `author`: name of the author
- `tags`: topics attached to the quote
- `tag_count`: number of tags
- `quote_length`: length of the quote

## 8. Commands To Demonstrate

Install required libraries:

```bash
python -m pip install -r requirements.txt
```

Run the scraper:

```bash
python src/scrape_quotes.py
```

Run the analysis:

```bash
python src/analyze_quotes.py
```

Run Task 2 and Task 3:

```bash
python src/eda_quotes.py
```

## 9. Output Files

The project creates:

- `data/quotes_dataset.csv`
- `output/top_quote_authors.svg`
- `output/top_quote_tags.svg`
- `output/quotes_by_page.svg`
- `output/web_scraping_report.txt`
- `output/task2_eda_report.md`
- `output/quote_length_distribution.svg`
- `output/tag_count_distribution.svg`
- `output/task3_visualization_story.md`
- `output/task3_dashboard.html`

## 10. Task 2: EDA Explanation

For EDA, explain that you asked questions before analysis, checked variables and data types, calculated summary statistics, identified trends, tested assumptions, and detected data issues.

Important findings:

- The dataset has 100 quote records.
- There are 50 unique authors.
- There are 137 unique tags.
- Albert Einstein appears most often.
- Love is the most common tag.
- Quote length has a few long outliers.
- No missing values or duplicate quote texts were found.

## 11. Task 3: Visualization Explanation

For visualization, explain that you transformed raw CSV data into visual charts and a dashboard.

Charts created:

- Top authors chart
- Top tags chart
- Quotes per page chart
- Quote length distribution chart
- Tag count distribution chart

The dashboard file is:

```text
output/task3_dashboard.html
```

## 12. How To Explain The Code

You can say:

"First, I used Requests to download each page. Then I used BeautifulSoup to understand the HTML structure. Each quote is inside a quote block, so I selected those blocks and extracted the text, author, and tags. I also followed the next button to scrape all pages. Finally, I saved the extracted data into a CSV file and analyzed it."

## 13. Conclusion

This project demonstrates how to collect public web data, handle HTML structure, follow page navigation, create a custom dataset, and perform basic analysis on the collected data.
