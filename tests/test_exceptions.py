from app.exceptions import (
    CalculatorError,
    InvalidOperationError,
    DivisionByZeroError,
    ConfigurationError,
    ValidationError,
)


def test_exceptions_exist():
    assert issubclass(InvalidOperationError, CalculatorError)
    assert issubclass(DivisionByZeroError, CalculatorError)
    assert issubclass(ConfigurationError, CalculatorError)
    assert issubclass(ValidationError, CalculatorError)