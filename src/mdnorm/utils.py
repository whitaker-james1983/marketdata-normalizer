"""Small shared helpers."""

from datetime import date, timedelta


def parse_decimal(value) -> float:
    """Parse a numeric field; accepts "1,234.56" and EU "1.234,56" forms."""
    if isinstance(value, str):
        text = value.strip()
        if "," in text and "." in text:
            if text.rfind(",") > text.rfind("."):
                text = text.replace(".", "").replace(",", ".")
            else:
                text = text.replace(",", "")
        elif "," in text:
            text = text.replace(",", ".")
        return float(text)
    return float(value)


def next_business_day(d: date, holidays: frozenset[date] = frozenset()) -> date:
    """Next trading day, skipping weekends and exchange holidays."""
    nd = d + timedelta(days=1)
    while nd.weekday() >= 5 or nd in holidays:
        nd += timedelta(days=1)
    return nd
