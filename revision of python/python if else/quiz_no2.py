"""
Quiz 3: ATM Withdrawal

Write a program that takes two inputs:

balance (the amount of money in the account)

withdraw (the amount the user wants to take out)

Conditions:

If withdraw is greater than balance, print "Insufficient Balance".

If withdraw is equal to balance, print "Account Empty".

If withdraw is less than balance, subtract it and print "Withdrawal Successful. Remaining Balance: X".

If withdraw is 0 or negative, print "Invalid Amount".
"""



balance = float(input("Enter your account balance: "))
withdraw = float(input("Enter the amount to withdraw: "))

if withdraw > balance:
    print("Insufficient balance")

elif withdraw == balance:
    print("Account Empty")

elif withdraw < balance and withdraw > 0:
    balance -= withdraw
    print("Withdrawal succesfully done. remaning balance is:", balance)

elif withdraw <= 0:
    print("invalid amount")



def prime_composite(k, i = 2):
    if k ==1: 

        print("1 is not composite or not a prime number: ")
        return
    if k==i :

        print("prime number")
        return
    
    if k % i == 0:
        print("Composite Number")
        return

    prime_composite(k, i + 1)
user_inputs = int(input("Enter the number: "))
prime_composite(user_inputs)