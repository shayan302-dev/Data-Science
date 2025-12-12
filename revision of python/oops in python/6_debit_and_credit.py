class Account:
    def __init__(self,balance, account):
        self.balanced = balance
        self.account = account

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
    
acc1 = Account(10000,12312)
acc1.debit(1000)
acc1.credit(2000)