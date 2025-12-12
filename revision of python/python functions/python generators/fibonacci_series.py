def fibonanci_series_generator(li):
    a = 0
    b = 1
    for _ in range(li + 1):
        yield a
        a , b = b, a + b

for i in fibonanci_series_generator(100):
    print(i)


