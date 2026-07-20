from datetime import date

from mdnorm.utils import next_business_day, parse_decimal


def test_parse_decimal_forms():
    assert parse_decimal("1,234.56") == 1234.56
    assert parse_decimal("1.234,56") == 1234.56
    assert parse_decimal(7) == 7.0


def test_next_business_day_skips_weekend():
    assert next_business_day(date(2026, 7, 10)) == date(2026, 7, 13)


def test_next_business_day_skips_holidays():
    holidays = frozenset({date(2026, 7, 14)})
    assert next_business_day(date(2026, 7, 13), holidays) == date(2026, 7, 15)
