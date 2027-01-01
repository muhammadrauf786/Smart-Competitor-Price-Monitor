# Smart Competitor Price Monitor: Price Drop Alerts, Honest Limits

A small Python sketch that reads competitor product addresses from a targets file, fetches each page, asks a language model for the main price, currency and stock status, appends results to a history file, and prints terminal alerts on a drop of at least ten percent or below your threshold.

Write-up with honest limits: https://muhammadrauf.com/smart-competitor-price-monitor-price-drop-alerts/

![Screenshot](docs/screenshot.png)

Demo output: default targets file, last recorded price lookup, and a price drop alert on sample data.

## Honest scope

- Credit: temperature 0.0, JSON mode, ten second fetch timeout, non-200 pages skipped, prompt excludes sponsored, related and bundled prices, two alert rules.
- First run monitors imaginary products. A missing targets file creates two example products with thresholds 500 and 100 and scans them in the same run, verified. History rows carry no sample marker. Roster has no threshold currency, variant, seller, your own price or interval. Duplicate addresses fetched and billed twice, trailing slash variant is a separate series.
- The page the model never sees. Structured product data in script tags deleted unread, meta and attribute prices and JavaScript rendered buy boxes never reach the model, flattened text cut at 12,000 characters verified, no evidence quote in the reply. PDF bytes accepted as a product page verified, private local address fetched verified, robots never read, spoofed old Chrome user agent, proxy scaling suggested in comments.
- A drop that is only a currency. Fixed: a drop alert now needs the same known currency on both sides, so 100 dollars followed by 80 euros is a currency switch, not a twenty percent drop, and an out of stock price is recorded without a buyable alert. Still open: threshold is a bare number with no currency, restock alerts nobody, last price is the last valid row in file order not newest timestamp, no alert memory so below threshold repeats every run, terminal only, no email, no schedule despite the daily claim.
- Replies, failures and the silent history. Fixed: model replies are validated before saving, so a negative or not-a-number price, an invented currency such as BANANA and stock as the word false no longer reach history, a numeric string price is parsed instead of crashing, and a bad threshold skips only that target. Still open: provider failure and malformed JSON leave no history row, exit still success. Missing key exits after the first fetch, discarding collected entries. Corrupt history widened on save verified. Formula product name written unsanitised verified. Licence file was empty despite the MIT claim, MIT added.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Smart-Competitor-Price-Monitor.git
cd Smart-Competitor-Price-Monitor
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, edit targets.csv after the first run creates it, then:
python -m src.logger --dir .
```

## Testing

Run `python -m pytest tests -q`. The suite covers default file creation, last price lookup, and reply validation: price parsing, known currency codes, the word false as stock, and currency switch not counting as a drop. Earlier static checks also found limits worth fixing before real use: private address and PDF accepted, provider failure leaving no row, and formula names unsanitised. No live competitor page or model call was made.

## Build order

1. Missing roster is an error, sample targets explicit and never logged as real.
2. Target identity with variant, seller, threshold currency, your price, deduplication.
3. Structured product data first, model fallback labelled with evidence quote.
4. Validate replies, positive finite price, currency allowlist, real boolean, failures logged.
5. Currency aware comparison, in stock alerts, restock alerts, cooldown memory.
6. Incremental safe saves, corrupt history refused, formula escaped, timezone timestamps, schedule and email.
7. Polite safe fetching, honest user agent, robots, rate limits, private addresses refused.
8. Offline stubbed tests for blocked page, currency switch, negative price and restock.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep product identity, currency and honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
