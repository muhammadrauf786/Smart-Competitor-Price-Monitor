# Product Requirements Document (PRD)

**Project Title:** Day 035 - Smart Competitor Price Monitor
**Category:** Python - Autonomous AI Web Scrapers & Agents
**Target Audience:** eCommerce Owners, Drop-shippers, Market Analysts.

## 1. Executive Summary & Objective
The "Smart Competitor Price Monitor" tracks a list of specific product URLs across competitor websites. It scrapes the pages daily, uses AI to extract the current price and stock status (ignoring ads or related products), and logs the data to a CSV. If the price drops below a certain threshold, it alerts the user.

## 2. Core Features & Capabilities
- **URL Roster:** Reads target URLs from a simple `targets.csv` file.
- **AI Price Extraction:** Relies on the LLM to find the "Main Product Price" in the raw HTML/Markdown, bypassing the need for fragile XPaths.
- **Historical Tracking:** Appends the date, time, and price to a `history.csv` file, creating a time-series dataset.
- **Alert System:** Prints a bold terminal warning (or sends an email) if a competitor drops their price by more than 10%.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Procedural Batch Processing.
- **Argument Parsing:** `click`.
- **Dependencies:** `python-dotenv`, `openai`, `beautifulsoup4`, `requests`, `pandas`.

### 3.1 Required Directory Structure
```text
Day_035_Smart_Competitor_Price_Monitor/
├── Day_035_Smart_Competitor_Price_Monitor_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── scraper.py
│   ├── price_analyzer.py
│   └── logger.py
└── tests/
    ├── __init__.py
    └── test_scraper.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "eCommerce Analytics" style. Shows example CSV outputs. "White-Hat Educational Disclaimer" included.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Setup Price Monitor project`.
  - **Commit 2:** Message: `Add requests and bs4 for basic HTML fetching`.
  - **Commit 3:** Message: `Implement LLM price extraction and CSV logging`.

## 5. Security & Edge Cases
- **Anti-Scraping Blocks:** Competitor sites (like Amazon or Walmart) heavily block `requests` via Cloudflare. The script should use a generic `User-Agent` header and suggest (in comments) the use of rotating proxies if running at scale.
- **Currency Handling:** The AI must normalize currencies (e.g., understanding that `$1,200.50` and `1200.5 USD` are the same float value) before saving to the CSV.
