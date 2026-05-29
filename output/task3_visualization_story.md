# Task 3: Data Visualization Story

## Story Title

What The Scraped Quote Dataset Reveals About Authors And Themes

## Main Insight

The scraped dataset shows that a small number of authors and themes appear more often than others. **Albert Einstein** is the most frequent author with 10 quotes, while **love** is the most common theme with 14 appearances.

## Visuals Created

1. `top_quote_authors.svg` shows the authors with the most quotes.
2. `top_quote_tags.svg` shows the most common themes.
3. `quotes_by_page.svg` checks whether scraping worked consistently across pages.
4. `quote_length_distribution.svg` shows whether quote lengths are normal or unusual.
5. `tag_count_distribution.svg` shows how many tags are usually attached to each quote.
6. `task3_dashboard.html` combines the most important visuals into one portfolio-style dashboard.

## Decision-Making Value

- A content website could use the top tag chart to understand popular themes.
- A quote recommendation system could prioritize common tags such as **love**.
- A data cleaning team could review the longest quotes before using quote length for modeling.
- A scraping team can use the page chart to confirm that pagination was handled correctly.

## Final Conclusion

The visuals make the dataset easier to understand than raw CSV rows. They reveal author concentration, popular topics, consistent page scraping, and possible quote-length anomalies.
