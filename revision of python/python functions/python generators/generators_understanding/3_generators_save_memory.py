def generator(n):
    for i in range(n):
        yield i

x = generator(3443432)
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))

# we can manully iteratre generators using the next keyword
def manullyiteration():
    yield 'banana'
    yield 'apple'
    yield 'kiwi'
    yield 'grapes'
y = manullyiteration()
print(next(y))