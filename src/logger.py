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

def get_last_price(history_path: Path, url: str) -> float:
    """Retrieves the last recorded price for a URL in history.csv."""
    if not history_path.exists():
        return None
    try:
        df = pd.read_csv(history_path)
        url_df = df[df["url"] == url]
        if not url_df.empty:
            return float(url_df.iloc[-1]["price"])
    except Exception:
        pass
    return None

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
        url = row["url"]
        name = row["name"]
        threshold = float(row["threshold_price"])
        
        click.echo(f"\n🕷️ Scanning: {name}...")
        web_text = fetch_page_text(url)
        
        if not web_text:
            click.echo("  ❌ Failed to fetch page content. Skipping.")
            continue
            
        click.echo("  🧠 Analyzing price via LLM...")
        data = extract_price_and_stock(web_text)
        
        price = data.get("price")
        currency = data.get("currency")
        in_stock = data.get("in_stock", False)
        
        if price is None:
            click.echo("  ❌ Price not found on page.")
            continue
            
        click.echo(f"  Price: {price} {currency or ''} | In Stock: {in_stock}")
        
        # Check alerts
        last_price = get_last_price(history_path, url)
        if last_price:
            pct_change = ((price - last_price) / last_price) * 100
            if pct_change <= -10.0:
                click.secho(f"  🚨 ALERT: Price dropped by {abs(pct_change):.1f}%! (Last: {last_price} -> Current: {price})", fg="red", bold=True)
                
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
