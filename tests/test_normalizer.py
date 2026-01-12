from mdnorm.normalizer import normalize_batch, normalize_record


def test_basic_row():
    row = {
        "instrument_id": "IBM",
        "side": "buy",
        "quantity": "100",
        "price": "182.5",
        "venue_mic": "XNYS",
    }
    record = normalize_record(row)
    assert record["instrument_id"] == "IBM"
    assert record["venue"] == "XNYS"


def test_batch():
    rows = [
        {
            "instrument_id": "IBM",
            "side": "buy",
            "quantity": 100,
            "price": 182.5,
            "venue_mic": "XNYS",
        }
    ]
    assert len(normalize_batch(rows)) == 1
