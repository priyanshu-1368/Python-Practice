class Calculator:
    def multiply(self, a, b, c=1):
        return a * b * c

calc = Calculator()
print("2 arguments:", calc.multiply(4, 5))
print("3 arguments:", calc.multiply(4, 5, 2))
