# Contributing

Thanks for your interest in the Smart Competitor Price Monitor sketch.

## Setup

- Python 3.9+, pip install -r requirements.txt
- Your own model key in a local environment file, never committed
- Test against stubbed product pages only, no live competitor fetch in tests

## Pull requests

- Explain what changed and how it was tested
- Cover blocked page, currency switch, negative price, corrupt history and restock
- Keep honest limits explicit, never present an unvalidated extraction as a pricing signal
