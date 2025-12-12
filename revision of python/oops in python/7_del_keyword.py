# we can delete the object and the attribute of the object using the del keyword

class Student:
    def __init__(self, name):
        self.name = name

s1 = Student("Shayyan")
print(s1.name)
del s1.name
print(s1.name)