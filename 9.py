class Person:
    species ="human"

    def __init__(self,name):
        self.name = name

p1 = Person("paras")
p2 = Person("computer")

print(p1.name)
print(p2.name)
print(p1.species)
print(p2.species)