from app.calculation import Calculation
from app.history import History, HistoryObserver
from app.calculator_memento import Caretaker
from app.calculator_config import CalculatorConfig


class CalculatorREPL:
    def __init__(self):
        self.config = CalculatorConfig()   
        self.history = History()
        self.observer = HistoryObserver(self.history)
        self.caretaker = Caretaker()

    def process_command(self, command):
        try:
            parts = command.strip().split()
            if not parts:
                return "Error"  # pragma: no cover

            cmd = parts[0].lower()

            if cmd in ["add", "subtract", "multiply", "divide", "power", "root"]:
                a = float(parts[1])
                b = float(parts[2])

                calc = Calculation(a, b, cmd)
                calc.add_observer(self.observer)
                result = calc.execute()

                self.caretaker.save(self.history.df.copy())

                return str(result)

            elif cmd == "history":
                return self.history.df.to_string()

            elif cmd == "clear":
                self.caretaker.save(self.history.df.copy())
                self.history.clear()
                return "History cleared"

            elif cmd == "undo":
                state = self.caretaker.undo()
                if state is not None:
                    self.history.df = state
                return "Undo complete"

            elif cmd == "redo":
                state = self.caretaker.redo()
                if state is not None:
                    self.history.df = state
                return "Redo complete"

            else:
                return "Error"

        except Exception: # pragma: no cover
            return "Error" # pragma: no cover