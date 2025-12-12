def generator(n):
    count =1
    while count <= n:
        yield count
        count = count + 1
user_input = int(input("Enter the number: "))
for i in generator(user_input):
    print(i)