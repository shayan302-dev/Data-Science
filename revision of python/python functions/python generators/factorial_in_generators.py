# printing number from 1 to 5 using the generator 
def numbers_iteration(n):
    count = 1
    result = 1
    while count <= n:
        result = result * count
        count = count + 1
    yield result

for i in numbers_iteration(5):
    print(i)

