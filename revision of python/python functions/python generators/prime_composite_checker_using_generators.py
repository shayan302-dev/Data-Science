def prime_composite_generator(k, n =2):
    if k== 1:
        yield '1 is not a primary number or not a composite number'
        return
    if k==n:
        yield 'prime Number'
        return
    if k % n == 0:
        yield 'composite Number'
        return

    for value in prime_composite_generator(k, n + 1):
        print(value)

user_input = int(input("Enter the number: "))
for i in prime_composite_generator(user_input):
    print(i)
