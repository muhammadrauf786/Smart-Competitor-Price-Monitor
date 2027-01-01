# Changelog

## [Unreleased] - 2027-01-01

- Validate model replies before saving: positive finite price only, numeric string prices parsed, currency must be a known code, stock word "false" read as false.
- Drop alerts need the same known currency on both sides, so a currency switch is not announced as a price drop. Out of stock prices are recorded without a buyable alert.
- A bad threshold or missing address skips only that target instead of crashing the run. Last price lookup skips rows with an unusable price.
- Added validation tests that run on the standard library only.

## [0.1.0] - 2026-12-28

Initial public release, published 2026-12-28.

Repository created: 2026-07-25. First commit committer date: 2021-07-21, which predates repository creation. It is labelled here for honesty, not as the release date.

Sketch scope: read competitor product addresses from a targets file, model extraction of price, currency and stock, history file append, terminal alerts on ten percent drop or below threshold. Unvalidated extraction and currency blind comparison are the central current limits. See README honest limits.
