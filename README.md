# Smart Competitor Price Monitor

Tracks competitor product prices automatically and alerts you when a price drops.

## What it does

- Reads a list of product URLs from `targets.csv`
- Scrapes competitor pages daily and uses an LLM to extract the main product price and stock status (ignoring ads and related products)
- Logs the date, time and price to `history.csv`, building a time-series record
- Alerts you if a competitor drops a price by more than 10%

## Tech Stack

- Python 3.9+
- `click` for the command-line interface
- `requests` + `beautifulsoup4` for fetching and parsing pages
- `openai` for LLM-based price extraction
- `pandas` for price history
- `python-dotenv` for API keys

## Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Add your OpenAI API key to a `.env` file
3. Add target product URLs to `targets.csv`
4. Run the monitor — prices and stock status are logged to `history.csv`, and a bold terminal warning appears when a price drops by more than 10%

## Project Structure

- `src/scraper.py` — fetches competitor pages
- `src/price_analyzer.py` — LLM-based price extraction
- `src/logger.py` — CSV history logging

## Note

Educational tool — respect the terms of service and robots.txt of the sites you monitor.

## License

MIT — see the LICENSE file.
