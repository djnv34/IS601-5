import pytest
from app.operations import (
    OperationFactory,
    OperationStrategy,
    RootOperation
)
from app.exceptions import (
    InvalidOperationError,
    DivisionByZeroError
)


# Test invalid operation in factory
def test_factory_invalid_operation():
    with pytest.raises(InvalidOperationError):
        OperationFactory.create("invalid_operation")


# Test divide by zero
def test_divide_by_zero():
    operation = OperationFactory.create("divide")

    with pytest.raises(DivisionByZeroError):
        operation.execute(10, 0)


# Test abstract base class behavior
def test_operation_strategy_not_implemented():
    op = OperationStrategy()

    with pytest.raises(NotImplementedError):
        op.execute(1, 1)


# Test zeroth root error
def test_root_zero_error():
    with pytest.raises(DivisionByZeroError):
        RootOperation().execute(4, 0)
        
# Test power operation works
def test_power_operation():
    from app.operations import OperationFactory
    operation = OperationFactory.create("power")
    assert operation.execute(2, 3) == 8


# Test root operation works
def test_root_operation():
    from app.operations import OperationFactory
    operation = OperationFactory.create("root")
    assert operation.execute(9, 2) == 3