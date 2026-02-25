import pytest
from app.input_validators import validate_numbers
from app.exceptions import ValidationError


def test_validate_numbers_success():
    a, b = validate_numbers("2", "3")
    assert a == 2.0
    assert b == 3.0


def test_validate_numbers_failure():
    with pytest.raises(ValidationError):
        validate_numbers("a", "b")