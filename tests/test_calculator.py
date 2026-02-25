# Tests for Calculator class.

from app.calculator_repl import CalculatorREPL


def test_repl_initialization():
    repl = CalculatorREPL()

    assert repl.history is not None
    assert repl.caretaker is not None
    assert repl.config is not None