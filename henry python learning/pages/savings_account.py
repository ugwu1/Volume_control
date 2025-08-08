from Account import Account

class SavingsAccount(Account):
    def _init_(self, balance):
        Account._init_(self, balance)

    def withdraw(self, amount, limit):
        if(amount < limit):
            super().withdraw(amount)
        else:
            print("Amount excced withdrawal limit")

savings = SavingsAccount(10000)
savings.withdraw(200, 1000)
print(savings.balance)