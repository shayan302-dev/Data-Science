# in python if and else are used for the conditional statements.

a = 10
b = 20
if a < b:
    print("a is less than b")
else:
    print("a is greater than b")


#  if else with and operator

if a < b and b > 15:
    print("Both conditions are true")
else:
    print("one of the conditon is false")


# if else with or operator

if a < b or b < 15:
    print("one of the condtion is true")
else:
    print("both conditions are false")


# if else with not operator

if not(a > b):
    print("a is not greater than b")
else:
    print("a is greater than b")


# nested if else

c = 30
if a < b:
    if b < c:
        print('a is less than b and b is less than c')
    else:
        print('a is less than b but b is not less than c')
else:
    print('a is not less than b')
    

# pass statement in if else

if a > b:
    pass
