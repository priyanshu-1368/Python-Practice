from abc import ABC, abstractmethod

class Transport(ABC):
    @abstractmethod
    def travel(self):
        pass

class Train(Transport):
    def travel(self):
        print("Train travels on railway tracks.")

class Plane(Transport):
    def travel(self):
        print("Plane flies in the sky.")

for mode in [Train(), Plane()]:
    mode.travel()
