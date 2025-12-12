def generator():
    yield 1
    yield "This is the string"
    yield 23.322
    yield True
    yield [1,2,3,4]

for i in generator():
    print(i)