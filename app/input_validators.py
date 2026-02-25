from app.exceptions import ValidationError


def validate_numbers(a, b):
    try:
        return float(a), float(b)
    except ValueError:
        raise ValidationError("Inputs must be numeric.")