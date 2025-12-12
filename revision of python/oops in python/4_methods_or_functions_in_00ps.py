# class Greeting_Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def welcome(self):
#         print(f'Hello {self.name}')

#     def Age(self):
#         print(f"You Entered the Age {self.age}")

# x = Greeting_Student("Shayan", 20)
# x.welcome()
# x.Age()

class ASM:
    def __init__(self, marks):
        self.marks = marks

    def avarage(self):
        sum_of_marks = sum(self.marks)
        len_of_marks = len(self.marks)
        print(f"The Avarage of Marks is {int(sum_of_marks / len_of_marks)}")

marks_list = [34,100,78]
student_mark_obj = ASM(marks_list)
student_mark_obj.avarage()
student_mark_obj.marks = [100,100,100]
student_mark_obj.avarage()