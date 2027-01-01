import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.validation import (
    normalize_currency,
    parse_in_stock,
    parse_price,
    same_currency,
    validate_extraction,
)


def test_parse_price_accepts_numbers_and_numeric_strings():
    assert parse_price(49.99) == 49.99
    assert parse_price("1,299.99") == 1299.99
    assert parse_price("$49.99") == 49.99


def test_parse_price_rejects_unusable_values():
    assert parse_price(-5) is None
    assert parse_price(0) is None
    assert parse_price(math.nan) is None
    assert parse_price(math.inf) is None
    assert parse_price(True) is None
    assert parse_price("free") is None
    assert parse_price(None) is None


def test_currency_must_be_a_known_code():
    assert normalize_currency("usd") == "USD"
    assert normalize_currency(" PKR ") == "PKR"
    assert normalize_currency("BANANA") is None
    assert normalize_currency(None) is None


def test_in_stock_word_false_is_false():
    assert parse_in_stock("false") is False
    assert parse_in_stock("true") is True
    assert parse_in_stock(True) is True
    assert parse_in_stock("maybe") is False


def test_validate_extraction_cleans_a_bad_reply():
    cleaned = validate_extraction(
        {"price": -5, "currency": "BANANA", "in_stock": "false"}
    )
    assert cleaned == {"price": None, "currency": None, "in_stock": False}


def test_validate_extraction_keeps_a_good_reply():
    cleaned = validate_extraction(
        {"price": "80", "currency": "eur", "in_stock": "true"}
    )
    assert cleaned == {"price": 80.0, "currency": "EUR", "in_stock": True}


def test_currency_switch_is_not_a_drop():
    assert same_currency("USD", "USD") is True
    assert same_currency("USD", "EUR") is False
    assert same_currency(None, "USD") is False
    assert same_currency("BANANA", "BANANA") is False
