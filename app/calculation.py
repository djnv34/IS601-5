from app.operations import OperationFactory


class Calculation:
    def __init__(self, a, b, operation):
        self.a = a
        self.b = b
        self.operation = operation
        self.result = None
        self.observers = []

    def add_observer(self, observer):
        self.observers.append(observer)

    def notify_observers(self):
        for observer in self.observers:
            observer.update(self)

    def execute(self):
        operation_strategy = OperationFactory.create(self.operation)
        self.result = operation_strategy.execute(self.a, self.b)

        self.notify_observers()
        return self.result