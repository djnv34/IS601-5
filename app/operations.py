import math
from app.exceptions import InvalidOperationError, DivisionByZeroError


class OperationStrategy:
    def execute(self, a, b):
        raise NotImplementedError


class AddOperation(OperationStrategy):
    def execute(self, a, b):
        return a + b


class SubtractOperation(OperationStrategy):
    def execute(self, a, b):
        return a - b


class MultiplyOperation(OperationStrategy):
    def execute(self, a, b):
        return a * b


class DivideOperation(OperationStrategy):
    def execute(self, a, b):
        if b == 0:
            raise DivisionByZeroError("Cannot divide by zero.")
        return a / b


class PowerOperation(OperationStrategy):
    def execute(self, a, b):
        return a ** b


class RootOperation(OperationStrategy):
    def execute(self, a, b):
        if b == 0:
            raise DivisionByZeroError("Cannot take zeroth root.")
        return a ** (1 / b)


class OperationFactory:
    @staticmethod
    def create(operation_type: str):
        operations = {
            "add": AddOperation,
            "subtract": SubtractOperation,
            "multiply": MultiplyOperation,
            "divide": DivideOperation,
            "power": PowerOperation,
            "root": RootOperation,
        }

        try:
            return operations[operation_type.lower()]()
        except KeyError:
            raise InvalidOperationError(f"Invalid operation: {operation_type}")


            