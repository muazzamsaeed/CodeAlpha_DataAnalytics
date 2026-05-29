# Task 2: Exploratory Data Analysis (EDA)

## Meaningful Questions Before Analysis

1. Which authors appear most frequently in the scraped dataset?
2. Which quote tags are most common?
3. Are quotes evenly distributed across web pages?
4. What is the typical quote length?
5. Are there unusually long quotes or possible outliers?
6. Are there missing values or duplicate records?
7. Do quotes with more tags tend to be longer?

## Dataset Structure

Total rows: 100

| Column | Data Type | Unique Values | Missing Values |
|---|---:|---:|---:|
| page | int | 10 | 0 |
| quote | str | 100 | 0 |
| author | str | 50 | 0 |
| tags | str | 84 | 3 |
| tag_count | int | 9 | 0 |
| quote_length | int | 76 | 0 |

## Summary Statistics

| Metric | Value |
|---|---:|
| Unique authors | 50 |
| Unique tags | 137 |
| Average quote length | 122.3 characters |
| Median quote length | 86.0 characters |
| Quote length standard deviation | 133.1 |
| Shortest quote | 34 characters |
| Longest quote | 1084 characters |
| Average tag count | 2.3 tags |
| Duplicate quote texts | 0 |

## Trends, Patterns, And Anomalies

- The dataset contains 100 quotes collected from 10 pages.
- The top author is **Albert Einstein** with 10 quotes.
- The most common tag is **love** with 14 appearances.
- Every page contains 10 to 10 quotes, so the scraping process collected pages consistently.
- The longest quote has 1084 characters, which is much higher than the average of 122.3; this is a clear length outlier.
- The outlier check found 10 unusually long quote length value(s).
- Core fields such as page, quote, author, tag count, and quote length have no missing values.
- The `tags` column has 3 empty value(s), meaning some quotes do not have topic labels.
- Duplicate quote text count is 0, so the dataset is suitable for analysis.

## Hypotheses And Assumptions Tested

Hypothesis 1: Some authors appear more often than others.
Result: Supported. Albert Einstein appears 10 times, more than other authors.

Hypothesis 2: The website has consistent pagination.
Result: Supported. The scraper collected quote records from all 10 pages.

Hypothesis 3: Quote themes are not evenly distributed.
Result: Supported. The tag **love** appears 14 times and is the strongest theme.

Hypothesis 4: The dataset may contain data quality issues.
Result: Supported in a limited way. There are no duplicate quote texts, but 3 row(s) have empty tags and there are long quote outliers.

## Data Issues To Address

- Some author names contain accented characters, so files should be opened with UTF-8 encoding.
- The `tags` column has 3 empty value(s), so tag-based analysis should account for untagged quotes.
- Very long quotes should be reviewed before using quote length in modeling.
- Tags are stored as comma-separated text, so advanced analysis may require splitting them into a separate tag table.
