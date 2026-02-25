# Tests for Calculation and Factory classes.

from app.calculation import Calculation
from app.history import History, HistoryObserver


def test_calculation_execution_and_observer():
    history = History()
    observer = HistoryObserver(history)

    calc = Calculation(2, 3, "add")
    calc.add_observer(observer)

    result = calc.execute()

    assert result == 5
    assert len(history.df) == 1
    assert history.df.iloc[0]["result"] == 5