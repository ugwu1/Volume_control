class Account:
    def __init__(self,balance):
        self.balance = balance

    def _init_(self, balance):
        self.balance = balance

    def withdraw(self, amount,):
        if amount < self.balance:
            self.balance = self.balance - amount
            print(self.balance)

    def deposit(self, amount):
        self.balance += amount
        print(self.balance)



class CurrentAccount:
    def __init__(self, balance):
        self.balance = balance

class SavingsAccount:
    def __init__(self, balance):
        self.balance = balance

