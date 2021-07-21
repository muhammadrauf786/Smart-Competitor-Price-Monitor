"""
Day 035 - Smart Competitor Price Monitor
src/scraper.py

HTML scraper using requests and bs4 with custom User-Agent to bypass simple anti-bot systems.
"""

import requests
from bs4 import BeautifulSoup

# Suggestions for scaling: Use rotating proxies (e.g. ScraperAPI, ZenRows)
# proxies = { "http": "http://user:pass@proxy_ip:port" }

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8"
}

def fetch_page_text(url: str) -> str:
    """Fetches raw webpage body text, discarding script/style tags to save tokens."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        if response.status_code != 200:
            print(f"⚠️ HTTP Error {response.status_code} fetching: {url}")
            return ""
            
        soup = BeautifulSoup(response.content, "html.parser")
        
        # Strip script & style
        for s in soup(["script", "style", "nav", "footer", "header"]):
            s.decompose()
            
        return soup.get_text(separator="\n").strip()
    except Exception as e:
        print(f"⚠️ Connection error fetching {url}: {e}")
        return ""
