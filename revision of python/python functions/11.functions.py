# printing factorial using the recurrsion of the function
# def fact(n):
    # if n ==0 or n == 1:
#         return 1
#     return fact(n -1) * n

# user_input = int(input("Enter the number: "))
# x = fact(user_input)
# print(x)


# Enter the number 7

# 7 is prime number.

# 6 is composite.

# def prime_components(k):
#     if k ==1:
#         print("One is not a prime number or not a composite number")
#     if k > 1:
#         for i in range(2,k):
#             if k % i == 0:
#                 print("composite")
#                 break
#         else:
#              print("Prime Number")
# user_input  = int(input("Enter the number1: "))
# prime_components(user_input)


def prime_composite(k, n = 2):
    if k ==1:
        print("1 is not a composite number or not a primary number")
        return
    if k == n:
        print("prime number")
        return
    if k % n ==0:
        print("composite number")
        return
    prime_composite(k, n + 1)

user_input = int(input("Enter the number: "))
x = prime_composite(user_input)
print(x)




# def simple(k):
#     print("hello")
#     return simple(k-1)

# o = simple(6)
# print(o)

