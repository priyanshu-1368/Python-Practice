class Base:
    def display(self):
        print("Display method from Base class.")

class Derived(Base):
    def display(self):
        super().display()
        print("Display method from Derived class.")

obj = Derived()
obj.display()
