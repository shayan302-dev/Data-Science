"""
Quiz 4: Electricity Bill Calculator

Write a program that takes units consumed as input and calculates the bill:

If units ≤ 100 → Rate = 5 per unit

If 101–200 → Rate = 7 per unit

If 201–300 → Rate = 10 per unit

If > 300 → Rate = 15 per unit

Also:

If bill amount > 2000 → add 10% surcharge.

Finally, print the total bill.
"""

units_consumed = int(input("Enter the numbers of unit you consumed: "))

if units_consumed <= 100:
    total_bill = units_consumed * 5
elif units_consumed <=200:
    total_bill = units_consumed * 7 
elif units_consumed <= 300:
    total_bill = units_consumed * 10
elif units_consumed > 300:
    total_bill = units_consumed * 15
if total_bill > 2000:
    total_bill *= 1.1

print("Your total bill is", int(total_bill))


