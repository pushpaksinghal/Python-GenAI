# Problem 2: Base and Derived Class Interaction
# Machine base class; Printer overrides start().

class Machine:
    def start(self):
        print("Machine started.")

class Printer(Machine):
    def start(self):
        print("Printer started printing...")

p = Printer()
p.start()  # Expected: Printer started printing...
