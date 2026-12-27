# Smart Competitor Price Monitor: Price Drop Alerts, Honest Limits

A small Python sketch that reads competitor product addresses from a targets file, fetches each page, asks a language model for the main price, currency and stock status, appends results to a history file, and prints terminal alerts on a drop of at least ten percent or below your threshold.

Write-up with honest limits: https://muhammadrauf.com/smart-competitor-price-monitor-price-drop-alerts/

## Honest scope

- Credit: temperature 0.0, JSON mode, ten second fetch timeout, non-200 pages skipped, prompt excludes sponsored, related and bundled prices, two alert rules.
- First run monitors imaginary products. A missing targets file creates two example products with thresholds 500 and 100 and scans them in the same run, verified. History rows carry no sample marker. Roster has no threshold currency, variant, seller, your own price or interval. Duplicate addresses fetched and billed twice, trailing slash variant is a separate series.
- The page the model never sees. Structured product data in script tags deleted unread, meta and attribute prices and JavaScript rendered buy boxes never reach the model, flattened text cut at 12,000 characters verified, no evidence quote in the reply. PDF bytes accepted as a product page verified, private local address fetched verified, robots never read, spoofed old Chrome user agent, proxy scaling suggested in comments.
- A drop that is only a currency. Currency stored but never compared: 100 dollars followed by 80 euros announced as a twenty percent drop verified. Threshold is a bare number with no currency. Out of stock alerts like buyable verified, restock alerts nobody. Last price is last row in file order not newest timestamp verified, zero disables the percentage rule, no alert memory so below threshold repeats every run, terminal only, no email, no schedule despite the daily claim.
- Replies, failures and the silent history. Negative price minus five in currency BANANA with stock as the word false saved to history verified. String price crashes and discards earlier entries verified, bad threshold word the same verified, not-a-number price saved empty verified. Provider failure and malformed JSON leave no history row verified, exit still success. Missing key exits after the first fetch, discarding collected entries. Corrupt history widened on save verified. Formula product name written unsanitised verified. Licence file was empty despite the MIT claim, MIT added. Tests cover file creation and last price only, and their import style fails as committed verified.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Smart-Competitor-Price-Monitor.git
cd Smart-Competitor-Price-Monitor
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, edit targets.csv after the first run creates it, then:
python -m src.logger --dir .
```

## Testing

Checked 28 December 2026. All four Python files compile. Behaviour verified by direct execution with stubbed dependencies and real pandas file handling, covering default example targets, 403 skipped, private address and PDF accepted, truncation, negative invented currency saved, euro read as dollar drop, string price and bad threshold crashes, provider failure leaving no row, corrupt history widened, formula name unsanitised, not-a-number saved empty, test import failing. Existing test suite not run, pytest, click, model library, dotenv and HTML parser not installed. No live competitor page or model call made.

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
