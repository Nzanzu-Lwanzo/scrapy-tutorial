# Scrapper

## Debugging and problem log

For all subsequent debugging and troubleshooting work, update this README with each problem encountered:

- **Problem:** A short description of the problem encountered.
- **Issue:** The root cause or issue identified.
- **Solution:** The steps taken to resolve it and how to verify the fix.

### Spider not found when crawling quotes

- **Problem:** Running `scrapy crawl quotes` raised `KeyError: 'Spider not found: quotes'`.
- **Issue:** The spider was registered with the name `quotes_spider`, but the crawl command requested `quotes`.
- **Solution:** Set the spider's `name` to `quotes`. From the Scrapy project directory (`src/`), verify discovery with `scrapy list` and run `scrapy crawl quotes`.