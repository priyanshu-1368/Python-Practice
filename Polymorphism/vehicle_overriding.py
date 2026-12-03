class Vehicle:
    def start(self):
        print("Starting the vehicle...")

class Bike(Vehicle):
    def start(self):
        print("Bike started using self-start button.")

class Car(Vehicle):
    def start(self):
        print("Car started using ignition key.")

Bike().start()
Car().start()
