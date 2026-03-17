class Memento:
    def __init__(self, state):
        self._state = state

    def get_state(self):
        return self._state


class Originator:
    def __init__(self):
        self.state = ""

    def set_state(self, state):
        self.state = state

    def save(self):
        return Memento(self.state)

    def restore(self, memento):
        self.state = memento.get_state()


class Caretaker:
    def __init__(self):
        self._mementos = []

    def add(self, memento):
        self._mementos.append(memento)

    def get_last(self):
        if self._mementos:
            return self._mementos.pop()
        return None
