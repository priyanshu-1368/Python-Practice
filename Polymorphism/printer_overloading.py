class Printer:
    def print(self, arg1, arg2=None):
        if arg2 is not None:
            print(f"Both values: {arg1} and {arg2}")
        elif isinstance(arg1, str):
            print(f"String value: {arg1}")
        elif isinstance(arg1, int):
            print(f"Integer value: {arg1}")
        else:
            print(f"Value: {arg1}")

p = Printer()
p.print("Hello Python")
p.print(101)
p.print("Roll No", 42)
