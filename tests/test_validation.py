from mdnorm.validation import ValidationError, validate_record

GOOD = {
    "instrument_id": "IBM",
    "side": "BUY",
    "quantity": 100.0,
    "price": 182.5,
    "venue": "XNYS",
    "instrument_kind": "equity",
}


def test_good_record_passes():
    validate_record(GOOD)


def test_missing_field_rejected():
    bad = {k: v for k, v in GOOD.items() if k != "venue"}
    try:
        validate_record(bad)
    except ValidationError:
        return
    raise AssertionError("expected ValidationError")


def test_negative_quantity_rejected():
    try:
        validate_record({**GOOD, "quantity": -1.0})
    except ValidationError:
        return
    raise AssertionError("expected ValidationError")
