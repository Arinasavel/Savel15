class MooreMachine:
    def __init__(self):
        self.state = "Стоит"
        self.transitions = {
            "Стоит": {
                "call_up": "Едет вверх",
                "call_down": "Едет вниз",
                "arrived": "Стоит",
                "timer": "Стоит"
            },
            "Едет вверх": {
                "call_up": "Едет вверх",
                "call_down": "Едет вниз",
                "arrived": "Двери открыты",
                "timer": "Едет вверх"
            },
            "Едет вниз": {
                "call_up": "Едет вверх",
                "call_down": "Едет вниз",
                "arrived": "Двери открыты",
                "timer": "Едет вниз"
            },
            "Двери открыты": {
                "call_up": "Двери открыты",
                "call_down": "Двери открыты",
                "arrived": "Двери открыты",
                "timer": "Стоит"
            },
        }
        self.outputs = {
            "Стоит": "do_nothing",
            "Едет вверх": "go_up",
            "Едет вниз": "go_down",
            "Двери открыты": "open_doors",
        }

    def get_output(self):
        return self.outputs[self.state]

    def process(self, event):
        self.state = self.transitions[self.state][event]
        return self.get_output()


class MealyMachine:
    def __init__(self):
        self.state = "Стоит"
        self.transitions = {
            "Стоит": {
                "call_up": ("Едет вверх", "go_up"),
                "call_down": ("Едет вниз", "go_down"),
                "arrived": ("Стоит", "do_nothing"),
                "timer": ("Стоит", "do_nothing"),
            },
            "Едет вверх": {
                "call_up": ("Едет вверх", "go_up"),
                "call_down": ("Едет вниз", "go_down"),
                "arrived": ("Двери открыты", "open_doors"),
                "timer": ("Едет вверх", "go_up"),
            },
            "Едет вниз": {
                "call_up": ("Едет вверх", "go_up"),
                "call_down": ("Едет вниз", "go_down"),
                "arrived": ("Двери открыты", "open_doors"),
                "timer": ("Едет вниз", "go_down"),
            },
            "Двери открыты": {
                "call_up": ("Двери открыты", "do_nothing"),
                "call_down": ("Двери открыты", "do_nothing"),
                "arrived": ("Двери открыты", "open_doors"),
                "timer": ("Стоит", "close_doors"),
            },
        }

    def process(self, event):
        next_state, action = self.transitions[self.state][event]
        self.state = next_state
        return action
import time
import random


random.seed(42)
events = ["call_up", "call_down", "arrived", "timer"]
sequence = [random.choice(events) for _ in range(10000)]


moore = MooreMachine()
t0 = time.perf_counter()
for event in sequence:
    moore.process(event)
moore_time = time.perf_counter() - t0

mealy = MealyMachine()
t0 = time.perf_counter()
for event in sequence:
    mealy.process(event)
mealy_time = time.perf_counter() - t0


print("Время работы автомата Мура:", moore_time, "сек")
print("Время работы автомата Мили:", mealy_time, "сек")

if moore_time < mealy_time:
    print("Быстрее: автомат Мура")
else:
    print("Быстрее: автомат Мили")
