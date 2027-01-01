"""
Day 035 - Smart Competitor Price Monitor
src/logger.py

Manages target lists, historical CSV logging, and alerts. Runs the main Click CLI.
"""

import sys
import datetime
from pathlib import Path
import pandas as pd
import click

from .scraper import fetch_page_text
from .price_analyzer import extract_price_and_stock
from .validation import parse_price, normalize_currency, validate_extraction, same_currency

TARGETS_FILE = "targets.csv"
HISTORY_FILE = "history.csv"

def init_files_if_missing(base_dir: Path):
    """Creates boilerplate targets.csv and history.csv if they do not exist."""
    targets_path = base_dir / TARGETS_FILE
    if not targets_path.exists():
        df = pd.DataFrame([
            {"url": "https://example.com/item1", "name": "Test Item 1", "threshold_price": 500.0},
            {"url": "https://example.com/item2", "name": "Test Item 2", "threshold_price": 100.0}
        ])
        df.to_csv(targets_path, index=False)
        print(f"Created default targets.csv: {targets_path}")
        
    history_path = base_dir / HISTORY_FILE
    if not history_path.exists():
        df = pd.DataFrame(columns=["timestamp", "url", "name", "price", "currency", "in_stock"])
        df.to_csv(history_path, index=False)

def get_last_record(history_path: Path, url: str):
    """Retrieves the last valid recorded price and currency for a URL.

    Rows with an unusable price are skipped instead of crashing or
    being compared against, so one corrupt row cannot hide the last
    good price before it.
    """
    if not history_path.exists():
        return None
    try:
        df = pd.read_csv(history_path)
        url_df = df[df["url"] == url]
        for _, row in url_df.iloc[::-1].iterrows():
            price = parse_price(row.get("price"))
            if price is not None:
                return {"price": price, "currency": normalize_currency(row.get("currency"))}
    except Exception:
        pass
    return None

def get_last_price(history_path: Path, url: str) -> float:
    """Retrieves the last valid recorded price for a URL in history.csv."""
    record = get_last_record(history_path, url)
    return record["price"] if record else None

@click.command()
@click.option("--dir", "-d", default=".", help="Directory to load/save target files.")
def main(dir):
    """Smart Competitor Price Monitor - Scrapes and analyzes competitor products."""
    base_dir = Path(dir)
    init_files_if_missing(base_dir)
    
    targets_path = base_dir / TARGETS_FILE
    history_path = base_dir / HISTORY_FILE
    
    try:
        targets_df = pd.read_csv(targets_path)
    except Exception as e:
        click.echo(f"❌ Failed to read targets: {e}")
        sys.exit(1)
        
    history_entries = []
    
    for _, row in targets_df.iterrows():
        url = str(row.get("url") or "").strip()
        name = str(row.get("name") or "").strip() or url
        if not url or url.lower() == "nan":
            click.echo("  ❌ Target without a usable address. Skipping.")
            continue
        threshold = parse_price(row.get("threshold_price"))
        if threshold is None:
            click.echo(f"  ❌ Bad threshold for {name}. Skipping this target.")
            continue
        
        click.echo(f"\n🕷️ Scanning: {name}...")
        web_text = fetch_page_text(url)
        
        if not web_text:
            click.echo("  ❌ Failed to fetch page content. Skipping.")
            continue
            
        click.echo("  🧠 Analyzing price via LLM...")
        data = validate_extraction(extract_price_and_stock(web_text))
        
        price = data.get("price")
        currency = data.get("currency")
        in_stock = data.get("in_stock", False)
        
        if price is None:
            click.echo("  ❌ Price not found on page.")
            continue
            
        click.echo(f"  Price: {price} {currency or ''} | In Stock: {in_stock}")
        
        # Check alerts. An out of stock price is recorded but never
        # announced as buyable, and a drop is only a drop when the
        # currency stayed the same.
        if in_stock:
            last = get_last_record(history_path, url)
            if last and same_currency(last["currency"], currency):
                pct_change = ((price - last["price"]) / last["price"]) * 100
                if pct_change <= -10.0:
                    click.secho(f"  🚨 ALERT: Price dropped by {abs(pct_change):.1f}%! (Last: {last['price']} -> Current: {price})", fg="red", bold=True)
            if price < threshold:
                click.secho(f"  🚨 ALERT: Price {price} dropped below your target threshold {threshold}!", fg="green", bold=True)
            
        history_entries.append({
            "timestamp": datetime.datetime.now().isoformat(),
            "url": url,
            "name": name,
            "price": price,
            "currency": currency,
            "in_stock": in_stock
        })
        
    if history_entries:
        try:
            history_df = pd.read_csv(history_path)
            new_df = pd.DataFrame(history_entries)
            # Concat and save
            pd.concat([history_df, new_df], ignore_index=True).to_csv(history_path, index=False)
            click.echo(f"\n🎉 Saved {len(history_entries)} updates to {history_path}")
        except Exception as e:
            click.echo(f"❌ Failed to update history: {e}")

if __name__ == "__main__":
    main()
