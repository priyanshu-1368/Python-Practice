class Grandparent:
    pass

class Parent(Grandparent):
    pass

class Child(Parent):
    pass

print("Child subclass of Parent:", issubclass(Child, Parent))
print("Child subclass of Grandparent:", issubclass(Child, Grandparent))
print("Parent subclass of Grandparent:", issubclass(Parent, Grandparent))
print("Grandparent subclass of Child:", issubclass(Grandparent, Child))
