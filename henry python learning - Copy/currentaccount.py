from Account import Account

class CurrentAccount(Account):
    def _init_(self, balance):
        Account._init_(self, balance)

    def withdraw(self, amount, limit):
        if(amount < limit):
            super().withdraw(amount)
        else:
            print("Amount exeeds withdrawal limit")

current = CurrentAccount(10000)
current.withdraw(200, 1000)
print(current.balance)