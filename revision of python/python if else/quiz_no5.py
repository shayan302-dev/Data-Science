"""
Quiz 6: Movie Ticket Price

Write a program that takes:

Age of customer

Day (weekday or weekend)

Rules:

Ticket price = 500 by default

If age < 12 → 50% discount

If age > 60 → 30% discount

If it’s weekend → add 20% extra charge (after applying discount)

Print the final ticket price.

"""
customer_age = int(input("Enter your age: "))
day = input("Enter the day (e.g. 'weekday', 'weekend', 'saturday'): ").strip().lower()

# default discount = 0 
discount = 0
if customer_age < 12:
    discount = 50
elif customer_age > 60:
    discount = 30

base_price = 500.0
# apply discount
price = base_price * (1 - discount / 100)

# weekend check 
if day in ('weekend', 'saturday', 'sunday'):
    price *= 1.2  # add 20% after discount

print("Final ticket price:", round(price, 2))




"   shayyan   "
