import os
from app.history import History
from app.calculation import Calculation


def test_history_add_and_clear():
    history = History()
    calc = Calculation(2, 2, "add")
    calc.result = 4

    history.add(calc)
    assert len(history.df) == 1

    history.clear()
    assert len(history.df) == 0


def test_history_save_and_load(tmp_path):
    history = History()
    calc = Calculation(3, 3, "multiply")
    calc.result = 9
    history.add(calc)

    file_path = tmp_path / "history.csv"
    history.save_to_csv(file_path)

    new_history = History()
    new_history.load_from_csv(file_path)

    assert len(new_history.df) == 1
    assert new_history.df.iloc[0]["result"] == 9