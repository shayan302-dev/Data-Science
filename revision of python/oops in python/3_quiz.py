class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        self.total = sum(marks)
        self.length = len(marks)
        self.avarage = self.total / self.length
        print(self.name)
        print(self.avarage)

std = Student("Shayyan", [89,78,90])
# print(std.length)
