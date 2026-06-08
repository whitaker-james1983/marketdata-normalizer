"""Staging schema definitions."""

BASE_FIELDS = ("instrument_id", "side", "quantity", "price", "venue")
FX_FORWARD_FIELDS = ("settlement_ccy", "settlement_date")
INSTRUMENT_KINDS = ("equity", "future", "fx_forward")


def required_fields(kind: str) -> tuple[str, ...]:
    """Fields a normalized record must carry for the given instrument kind."""
    if kind == "fx_forward":
        return BASE_FIELDS + FX_FORWARD_FIELDS
    return BASE_FIELDS
