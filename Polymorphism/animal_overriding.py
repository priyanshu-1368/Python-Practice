class Animal:
    def speak(self):
        print("Animal makes a sound.")

class Dog(Animal):
    def speak(self):
        print("Dog: Bark! Bark!")

class Cat(Animal):
    def speak(self):
        print("Cat: Meow! Meow!")

for animal in [Dog(), Cat()]:
    animal.speak()
