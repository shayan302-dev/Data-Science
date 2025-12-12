class addition:
    college_name = "XYZ college"
    def __init__(self): # This is default constructor
        pass
    def __init__(self, num1, num2): # This is the parameterized constructors
        self.num1 = num1
        self.num2 = num2
        print(self.num1 + self.num2)

    
print(addition.college_name)


user_input = int(input("Enter the first number: "))
user_input1 = int(input("Enter the second number: " ))
add = addition(user_input, user_input1)
print(add.college_name)
add

add2 = addition(45,5)
add2
