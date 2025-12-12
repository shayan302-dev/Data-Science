class introduciton:
    def __init__(self, name, age):
       self.name = name
       self.age = age
       print(f"You Name is {name} and your Age is {age}")

user_input = input("Enter Your Name: ")
user_input2 = int(input("Enter Your Age: "))
intro_class = introduciton(user_input, user_input2)
intro_class


# class intro:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def Greet(self):
#         print(f"Hello {self.name} and your Age is {self.age}")

# user_input = input("Enter Your Name")
# user_input2 = int(input("Enter the age: "))
# obj = intro(user_input, user_input2)
# obj.Greet()