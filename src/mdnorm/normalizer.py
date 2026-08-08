"""Batch normalization for vendor payloads."""

from datetime import date

from mdnorm.schema import INSTRUMENT_KINDS
from mdnorm.vendors import VENDOR_DEFAULTS


def normalize_record(payload: dict, feed: str) -> dict:
    """Normalize a single vendor payload row to the staging schema."""
    record = {
        "instrument_id": payload["instrument_id"],
        "side": payload["side"].upper(),
        "quantity": float(payload["quantity"]),
        "price": float(payload["price"]),
        "venue": payload.get("venue_mic", VENDOR_DEFAULTS[feed]["venue_mic"]),
    }

    kind = payload.get("instrument_kind", "equity")
    if kind not in INSTRUMENT_KINDS:
        raise ValueError(f"unknown instrument_kind {kind!r}")
    record["instrument_kind"] = kind
    if kind == "fx_forward":
        # apex give-up rows omit settlement fields on FX forwards; fall
        # back to the vendor defaults, mirroring the venue_mic handling
        record["settlement_ccy"] = payload.get(
            "settlement_ccy", VENDOR_DEFAULTS[feed]["currency"]
        )
        record["settlement_date"] = payload.get(
            "settlement_date", date.today().isoformat()
        )

    return record


def normalize_batch(batch: list[dict], feed: str) -> list[dict]:
    """Normalize a vendor batch; raises on the first bad row."""
    if not batch:
        raise ValueError("empty batch")
    return [normalize_record(row, feed) for row in batch]
