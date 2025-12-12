class Account:
    def __init__(self,balance, account):
        self.balanced = balance
        self.__account = account  # here we make the account in to private

    def debit(self, amount):
        self.balanced -= amount
        print(f"Rs{amount} debit from the account")
        print("Total Balance is ", self.total_balanced())

    def credit(self, amount):
        self.balanced += amount
        print(f"Rs{amount} is credit in your acccount")
        print("Total Balance is ", self.total_balanced())

    def total_balanced(self):
        return self.balanced
    
# acc1 = Account(10000,12312)
# acc1.debit(1000)
# acc1.credit(2000)

# here we can print or know the account_no which is bad practice bcz acccount number is sensitve infor
# print(acc1.account) # so we have to make the account number private no one outside the class can call it
# so what we do we make it private by adding __ this beforee the variable name

# if we try to print the acccount an error will come that say Account class don't have accout attribute bcz we private it 




# We can also private the methods

class Greeting:
    def __init__(self, name):
        self.name = name


    def __Hello(self):
        return f'Hello {self.name}'

    def Weclome(self):
        return self.__Hello()
    
s2 = Greeting("Shayan")
# print(s2.__Hello()) # this will give error because it is private method 
print(s2.Weclome())