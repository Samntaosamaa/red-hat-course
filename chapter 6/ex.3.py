class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender


class Family:
    def __init__(self, father, mother, *children):
        self.father = father
        self.mother = mother
        self.children = list(children)

    def __lt__(self, other):
        return len(self.children) < len(other.children)

    def __eq__(self, other):
        return len(self.children) == len(other.children)

    def __gt__(self, other):
        return len(self.children) > len(other.children)


father1 = Person("Ahmed", 45, "M")
mother1 = Person("Sara", 40, "F")

father2 = Person("Ali", 50, "M")
mother2 = Person("Mona", 42, "F")

child1 = Person("Omar", 10, "M")
child2 = Person("Mariam", 8, "F")
child3 = Person("Adam", 5, "M")

family1 = Family(father1, mother1, child1)
family2 = Family(father2, mother2, child1, child2, child3)

print(family1 < family2)
print(family1 == family2)
print(family1 > family2)