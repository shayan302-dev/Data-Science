class A:
    v1 = "This is class A "

class B:
    v2 = "This is class B"

class C(A, B):
    v3 = "This is class C"

obj = C()
print(obj.v1)
print(obj.v2)
print(obj.v3)