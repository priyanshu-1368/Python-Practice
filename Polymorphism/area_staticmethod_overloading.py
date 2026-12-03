import math

class Geometry:
    @staticmethod
    def area(a, b=None):
        if b is None:
            return math.pi * (a ** 2)
        return a * b

print(f"Circle Area: {Geometry.area(7):.2f}")
print(f"Rectangle Area: {Geometry.area(5, 8)}")
