from mdnorm.normalizer import normalize_batch, normalize_record

ROW = {
    "instrument_id": "IBM",
    "side": "buy",
    "quantity": "100",
    "price": "182.5",
    "venue_mic": "XNYS",
}

FX_ROW = {
    "instrument_id": "EURUSD-3M",
    "side": "sell",
    "quantity": "1000000",
    "price": "1.0842",
    "venue_mic": "XNAS",
    "instrument_kind": "fx_forward",
    "settlement_ccy": "EUR",
    "settlement_date": "2026-09-14",
}


def test_basic_row():
    record = normalize_record(ROW, "apex")
    assert record["instrument_id"] == "IBM"
    assert record["side"] == "BUY"
    assert record["quantity"] == 100.0
    assert record["venue"] == "XNYS"
    assert record["instrument_kind"] == "equity"


def test_venue_defaults_to_vendor_primary():
    row = {k: v for k, v in ROW.items() if k != "venue_mic"}
    assert normalize_record(row, "apex")["venue"] == "XNAS"
    assert normalize_record(row, "corsica")["venue"] == "XPAR"


def test_fx_forward_carries_settlement_fields():
    record = normalize_record(FX_ROW, "apex")
    assert record["settlement_ccy"] == "EUR"
    assert record["settlement_date"] == "2026-09-14"


def test_unknown_kind_rejected():
    try:
        normalize_record({**ROW, "instrument_kind": "swap"}, "apex")
    except ValueError:
        return
    raise AssertionError("expected ValueError")


def test_empty_batch_rejected():
    try:
        normalize_batch([], "apex")
    except ValueError:
        return
    raise AssertionError("expected ValueError")
