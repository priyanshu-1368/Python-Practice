# 5. Family Details — Multi-Level Inheritance
# Create a class GrandFather with a constructor for grandfather_name and family_name.
# Add a method grandfather_info().
# Create a class Father that inherits from GrandFather. Its constructor should accept
# father_name, grandfather_name, and family_name; use super().__init__(). Add a
# method father_info().
# Create a class Child that inherits from Father. Its constructor should accept child_name,
# father_name, grandfather_name, and family_name; again use super().__init__().
# Add a method family_tree() that prints all three generations.


class GrandFather:
    def __init__(self, grandfather_name, family_name):
        self.grandfather_name = grandfather_name
        self.family_name = family_name

    def grandfather_info(self):
        print(f"Grandfather: {self.grandfather_name} {self.family_name}")


class Father(GrandFather):
    def __init__(self, father_name, grandfather_name, family_name):
        super().__init__(grandfather_name, family_name)
        self.father_name = father_name

    def father_info(self):
        print(f"Father: {self.father_name} {self.grandfather_name} {self.family_name}")


class Child(Father):
    def __init__(self, child_name, father_name, grandfather_name, family_name):
        super().__init__(father_name, grandfather_name, family_name)
        self.child_name = child_name

    def family_tree(self):
        self.grandfather_info()
        self.father_info()
        print(f"Child: {self.child_name} {self.father_name} {self.grandfather_name} {self.family_name}")


grandfather = GrandFather("Bhikhubhai", "Gangajaliya")
father = Father("Chetanbhai", "Bhikhubhai", "Gangajaliya")
child = Child("Priyanshu", "Chetanbhai", "Bhikhubhai", "Gangajaliya")

child.family_tree()
