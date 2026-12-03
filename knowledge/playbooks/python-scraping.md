title: Collect data from web pages
keywords: web scraping, veri çek, scrape, beautifulsoup, requests, site verisi, html parse
1. Check whether the site has an official API or data download first; respect its terms and robots rules.
2. Fetch with requests and a timeout, parse with BeautifulSoup (python3-bs4).
3. Pick elements by stable attributes; print a few results to check before processing many pages.
4. Wait between requests (1 to 2 seconds) and stop on errors.
5. Save results to CSV or JSON.
Pitfalls: hammering a site; parsing pages that need JavaScript (use their API or a browser).
