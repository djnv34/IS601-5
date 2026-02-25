from app.calculator_memento import Caretaker


def test_save_and_undo():
    caretaker = Caretaker()
    caretaker.save(10)

    state = caretaker.undo()
    assert state == 10


def test_redo():
    caretaker = Caretaker()
    caretaker.save(20)
    caretaker.undo()

    state = caretaker.redo()
    assert state == 20


def test_undo_empty():
    caretaker = Caretaker()
    assert caretaker.undo() is None


def test_redo_empty():
    caretaker = Caretaker()
    assert caretaker.redo() is None