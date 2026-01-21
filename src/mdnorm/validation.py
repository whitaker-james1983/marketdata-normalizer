"""Post-normalization record checks."""

from mdnorm.schema import BASE_FIELDS


class ValidationError(ValueError):
    """A normalized record failed staging-schema checks."""


def validate_record(record: dict) -> None:
    """Raise ValidationError on the first problem found."""
    missing = [f for f in BASE_FIELDS if record.get(f) is None]
    if missing:
        raise ValidationError(f"missing required fields: {', '.join(missing)}")
    if record["quantity"] <= 0:
        raise ValidationError("quantity must be positive")
    if record["price"] <= 0:
        raise ValidationError("price must be positive")
