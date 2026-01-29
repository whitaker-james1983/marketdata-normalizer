"""Batch normalization for vendor payloads."""


def normalize_record(payload: dict) -> dict:
    """Normalize a single vendor payload row to the staging schema."""
    return {
        "instrument_id": payload["instrument_id"],
        "side": payload["side"].upper(),
        "quantity": float(payload["quantity"]),
        "price": float(payload["price"]),
        "venue": payload["venue_mic"],
    }


def normalize_batch(batch: list[dict]) -> list[dict]:
    """Normalize a vendor batch; raises on the first bad row."""
    return [normalize_record(row) for row in batch]
