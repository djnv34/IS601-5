import pandas as pd


class HistoryObserver:
    def __init__(self, history):
        self.history = history

    def update(self, calculation):
        self.history.add(calculation)


class History:
    def __init__(self):
        self.df = pd.DataFrame(columns=["a", "b", "operation", "result"])

    def add(self, calculation):
        new_row = {
            "a": calculation.a,
            "b": calculation.b,
            "operation": calculation.operation,
            "result": calculation.result
        }
        self.df.loc[len(self.df)] = new_row

    def clear(self):
        self.df = self.df.iloc[0:0]

    def save_to_csv(self, filepath):
        self.df.to_csv(filepath, index=False)

    def load_from_csv(self, filepath):
        self.df = pd.read_csv(filepath)