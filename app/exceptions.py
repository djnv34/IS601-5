class CalculatorError(Exception):
    """Base calculator exception."""
    pass


class InvalidOperationError(CalculatorError):
    """Raised when an invalid operation is requested."""
    pass


class DivisionByZeroError(CalculatorError):
    """Raised when division by zero occurs."""
    pass


class ConfigurationError(CalculatorError):
    """Raised when configuration is invalid."""
    pass


class ValidationError(CalculatorError):
    """Raised when input validation fails."""
    pass