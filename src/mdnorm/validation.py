"""Post-normalization record checks."""

from mdnorm.schema import required_fields


class ValidationError(ValueError):
    """A normalized record failed staging-schema checks."""


def validate_record(record: dict) -> None:
    """Raise ValidationError on the first problem found."""
    kind = record.get("instrument_kind", "equity")
    missing = [f for f in required_fields(kind) if record.get(f) is None]
    if missing:
        raise ValidationError(f"missing required fields: {', '.join(missing)}")
    if record["quantity"] <= 0:
        raise ValidationError("quantity must be positive")
    if record["price"] <= 0:
        raise ValidationError("price must be positive")
