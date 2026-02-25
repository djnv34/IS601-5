import pytest
from app.calculator_repl import CalculatorREPL


def test_add_command():
    repl = CalculatorREPL()
    result = repl.process_command("add 2 3")
    assert "5" in result


def test_subtract_command():
    repl = CalculatorREPL()
    result = repl.process_command("subtract 5 3")
    assert "2" in result


def test_multiply_command():
    repl = CalculatorREPL()
    result = repl.process_command("multiply 4 2")
    assert "8" in result


def test_divide_command():
    repl = CalculatorREPL()
    result = repl.process_command("divide 10 2")
    assert "5" in result


def test_history_command():
    repl = CalculatorREPL()
    repl.process_command("add 1 1")
    result = repl.process_command("history")
    assert "add" in result.lower()


def test_clear_command():
    repl = CalculatorREPL()
    repl.process_command("add 1 1")
    repl.process_command("clear")
    assert repl.history.df.empty


def test_invalid_command():
    repl = CalculatorREPL()
    result = repl.process_command("invalid 1 2")
    assert "error" in result.lower()


def test_undo_redo():
    repl = CalculatorREPL()
    repl.process_command("add 1 1")
    repl.process_command("undo")
    repl.process_command("redo")
    assert not repl.history.df.empty