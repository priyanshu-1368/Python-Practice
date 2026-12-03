class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def show_details(self):
        print(f"Name: {self.name}, Salary: {self.salary}, Department: {self.department}")

mgr = Manager("Karan", 85000, "Engineering")
mgr.show_details()
