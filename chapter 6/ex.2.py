class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def __str__(self):
        return f"{self.name} ({self.age}, {self.gender})"


class Family:
    def __init__(self, father, mother, *children):
        self.father = father
        self.mother = mother
        self.children = list(children)

    def add(self, child):
        self.children.append(child)

    def __str__(self):
        return f"Father: {self.father}\nMother: {self.mother}\nChildren: {self.children}"


father = Person("Ahmed", 45, "M")
mother = Person("Sara", 40, "F")
child1 = Person("Ali", 15, "M")
child2 = Person("Mona", 12, "F")

family = Family(father, mother, child1, child2)

child3 = Person("Omar", 8, "M")
family.add(child3)

print(family)