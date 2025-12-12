try:
    a = int(input("Enter the number: "))
    lst = [12,3,4,5]
    print(lst[a])

except ValueError:
    print("Number entered is not an integer")

except IndexError:
    print("Index Error")