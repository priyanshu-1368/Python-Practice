class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def vehicle_info(self):
        print(f"Vehicle Brand: {self.brand}, Model: {self.model}")


class Car(Vehicle):
    def __init__(self, brand, model, fuel_type):
        super().__init__(brand, model)
        self.fuel_type = fuel_type

    def car_info(self):
        print(f"Car Brand: {self.brand}, Model: {self.model}, Fuel Type: {self.fuel_type}")


class ElectricCar(Car):
    def __init__(self, brand, model, fuel_type, battery_capacity):
        super().__init__(brand, model, fuel_type)
        self.battery_capacity = battery_capacity

    def electric_car_info(self):
        print(f"Electric Car Brand: {self.brand}, Model: {self.model}, Fuel Type: {self.fuel_type}, Battery Capacity: {self.battery_capacity} kWh")


vehicle = Vehicle("Toyota", "Corolla")
vehicle.vehicle_info()
print()
car = Car("Honda", "Civic", "Gasoline")
car.car_info()
print()
electric_car = ElectricCar("Tesla", "Model 3", "Electric", 75)
electric_car.electric_car_info()
