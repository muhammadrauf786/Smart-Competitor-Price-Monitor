import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from logger import get_last_price, init_files_if_missing, TARGETS_FILE, HISTORY_FILE

def test_init_files_if_missing(tmp_path):
    init_files_if_missing(tmp_path)
    
    assert (tmp_path / TARGETS_FILE).exists()
    assert (tmp_path / HISTORY_FILE).exists()

def test_get_last_price(tmp_path):
    import pandas as pd
    history_path = tmp_path / HISTORY_FILE
    df = pd.DataFrame([
        {"timestamp": "2023-01-01", "url": "https://example.com/test", "name": "Test", "price": 450.0, "currency": "USD", "in_stock": True}
    ])
    df.to_csv(history_path, index=False)
    
    last_price = get_last_price(history_path, "https://example.com/test")
    assert last_price == 450.0
