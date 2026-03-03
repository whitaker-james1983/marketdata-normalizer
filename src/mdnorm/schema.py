"""Staging schema definitions."""

BASE_FIELDS = ("instrument_id", "side", "quantity", "price", "venue")
INSTRUMENT_KINDS = ("equity", "future")


def required_fields(kind: str) -> tuple[str, ...]:
    """Fields a normalized record must carry for the given instrument kind."""
    return BASE_FIELDS
