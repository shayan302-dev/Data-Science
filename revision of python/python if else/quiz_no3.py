"""
🔹 Quiz 4: Triangle Type Checker

Write a program that takes three sides of a triangle as input (a, b, c).

If all sides are equal → "Equilateral Triangle".

If exactly two sides are equal → "Isosceles Triangle".

If all sides are different → "Scalene Triangle".

If the sides don’t form a valid triangle (sum of any two sides must be greater than the third), print "Not a Triangle".
"""
side1 = int(input("Enter the first side: "))
side2 = int(input("Enter the second side: "))
side3 = int(input("Enter the third side: "))

if side1 == side2 == side3:
    print("Equilateral Triangle")
elif side1 == side2 or side1 == side3 or side2 == side3:
    print('Isosceles Triangle')

elif side1 != side2 or side1 != side3 or side2 != side3:
    print("Scalene Triangle")
else:
    print("invalid input")
