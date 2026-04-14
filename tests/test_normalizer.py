from mdnorm.normalizer import normalize_batch, normalize_record

ROW = {
    "instrument_id": "IBM",
    "side": "buy",
    "quantity": "100",
    "price": "182.5",
    "venue_mic": "XNYS",
}


def test_basic_row():
    record = normalize_record(ROW, "apex")
    assert record["instrument_id"] == "IBM"
    assert record["side"] == "BUY"
    assert record["quantity"] == 100.0
    assert record["venue"] == "XNYS"


def test_venue_defaults_to_vendor_primary():
    row = {k: v for k, v in ROW.items() if k != "venue_mic"}
    assert normalize_record(row, "apex")["venue"] == "XNAS"
    assert normalize_record(row, "corsica")["venue"] == "XPAR"


def test_empty_batch_rejected():
    try:
        normalize_batch([], "apex")
    except ValueError:
        return
    raise AssertionError("expected ValueError")
