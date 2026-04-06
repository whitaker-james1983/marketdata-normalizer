"""Batch normalization for vendor payloads."""

from mdnorm.vendors import VENDOR_DEFAULTS


def normalize_record(payload: dict, feed: str) -> dict:
    """Normalize a single vendor payload row to the staging schema."""
    return {
        "instrument_id": payload["instrument_id"],
        "side": payload["side"].upper(),
        "quantity": float(payload["quantity"]),
        "price": float(payload["price"]),
        "venue": payload.get("venue_mic", VENDOR_DEFAULTS[feed]["venue_mic"]),
    }


def normalize_batch(batch: list[dict], feed: str) -> list[dict]:
    """Normalize a vendor batch; raises on the first bad row."""
    if not batch:
        raise ValueError("empty batch")
    return [normalize_record(row, feed) for row in batch]
