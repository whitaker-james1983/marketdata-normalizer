"""Small shared helpers."""

from datetime import date, timedelta


def parse_decimal(value) -> float:
    """Parse a numeric field that may arrive as str or number."""
    return float(value)


def next_business_day(d: date) -> date:
    """Next weekday (exchange holidays are feed-specific and not handled here)."""
    nd = d + timedelta(days=1)
    while nd.weekday() >= 5:
        nd += timedelta(days=1)
    return nd
