# 11. Implement encapsulation using a private balance variable.

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Rs. {amount} deposited successfully!")
        else:
            print("Invalid deposit amount!")
    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print(f"Rs. {amount} withdrawn successfully!")
        else:
            print("Insufficient balance or invalid amount!")
    def get_balance(self):
        return self.__balance

account = BankAccount(5000)
account.deposit(6000)
account.withdraw(2500)
print("Current Balance:", account.get_balance())
        