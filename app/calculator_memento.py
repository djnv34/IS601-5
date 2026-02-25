class Caretaker:
    def __init__(self):
        self.history = []
        self.redo_stack = []

    def save(self, state):
        self.history.append(state)
        self.redo_stack.clear()

    def undo(self):
        if not self.history:
            return None

        state = self.history.pop()
        self.redo_stack.append(state)
        return state

    def redo(self):
        if not self.redo_stack:
            return None

        state = self.redo_stack.pop()
        self.history.append(state)
        return state