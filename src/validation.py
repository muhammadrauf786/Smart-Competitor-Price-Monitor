"""
Validation for model-extracted price data.

The language model reply is untrusted input: it can return a negative or
not-a-number price, an invented currency, or the word "false" where a
boolean belongs. Nothing reaches the history file or an alert until it
passes through here. Standard library only, so it can be tested without
the scraping or model dependencies installed.
"""

import math
import re

# Currencies this monitor will compare and store. An invented code such
# as "BANANA" is dropped instead of saved.
KNOWN_CURRENCIES = {
    "AED", "AUD", "BDT", "BRL", "CAD", "CHF", "CNY", "CZK", "DKK", "EGP",
    "EUR", "GBP", "HKD", "IDR", "ILS", "INR", "JPY", "KES", "KRW", "KWD",
    "LKR", "MXN", "MYR", "NGN", "NOK", "NPR", "NZD", "PHP", "PKR", "PLN",
    "QAR", "RUB", "SAR", "SEK", "SGD", "THB", "TRY", "UAH", "USD", "VND",
    "ZAR",
}

_CURRENCY_RE = re.compile(r"^[A-Z]{3}$")
_PRICE_SYMBOLS = "$€£¥₹"


def parse_price(value):
    """Return a positive finite float price, or None if unusable.

    Accepts numbers and numeric strings such as "1,299.99" or "$49.99".
    Rejects booleans, zero, negatives, NaN, infinity and other text.
    """
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        price = float(value)
    elif isinstance(value, str):
        text = value.strip().strip(_PRICE_SYMBOLS).strip().replace(",", "")
        if not text:
            return None
        try:
            price = float(text)
        except ValueError:
            return None
    else:
        return None
    if not math.isfinite(price) or price <= 0:
        return None
    return price


def normalize_currency(value):
    """Return an upper-case known currency code, or None."""
    if not isinstance(value, str):
        return None
    code = value.strip().upper()
    if not _CURRENCY_RE.match(code) or code not in KNOWN_CURRENCIES:
        return None
    return code


def parse_in_stock(value):
    """Return a real boolean; unknown values count as not in stock."""
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        text = value.strip().lower()
        if text in ("true", "yes", "1", "in stock"):
            return True
        if text in ("false", "no", "0", "out of stock"):
            return False
        return False
    if isinstance(value, (int, float)) and value in (0, 1):
        return bool(value)
    return False


def validate_extraction(data):
    """Clean one model reply into price, currency and in_stock fields."""
    if not isinstance(data, dict):
        return {"price": None, "currency": None, "in_stock": False}
    price = parse_price(data.get("price"))
    currency = normalize_currency(data.get("currency")) if price else None
    return {
        "price": price,
        "currency": currency,
        "in_stock": parse_in_stock(data.get("in_stock", False)),
    }


def same_currency(first, second):
    """True only when both sides carry the same known currency.

    A drop from 100 USD to 80 EUR is a currency switch, not a twenty
    percent drop, and an unknown currency cannot be compared safely.
    """
    first_code = normalize_currency(first)
    second_code = normalize_currency(second)
    return first_code is not None and first_code == second_code
