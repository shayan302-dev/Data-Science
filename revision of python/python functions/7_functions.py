# Write a function to find the factoril of the n and n is the parameter
def factorial(a):
    b = 1
    i = 1
    while i <= a:
        b = b * i
        # print(b)
        i+=1
    print(b)
factorial(5)        