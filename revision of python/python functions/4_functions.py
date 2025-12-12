# Default Parameters
# Assinging a default value to parameter which is used when no argument is passed

def default(a = 1, b = 1):
    print(a * b)
    return a * b
default()

# This will give the error 

# def default(a,b):
#     print(a * b)
#     return a * b
# default()


def default(a, b = 1):
    print(a * b)
    return a * b
default(34)