# functions with paramters

def sum(a,b):
    sum = a + b
    return(sum)
x = sum(2,3)
print(x)

# without Parameters
def sum():
    a = int(input("Enter the number: "))
    b = int(input("Enter the number: "))
    sum = a + b
    return sum
# x = sum()
# print(x)

# with if else
def pos_neg():
    a  = int(input("Enter the  number: "))
    if a > 0:
        print("number is postive")
    elif a < 0:
        print("number is negative")
    else:
        print("number is zero")
# pos_neg()

# checking even odd
def even_odd():
    a = int(input("Enter the number: "))
    if a % 2 == 0:
        print("Number is even")
    else:
        print("Number is odd")
# even_odd()


