# 6. Create a BankAccount class with deposit and withdrawal methods.

class BankAccount:
    def __init__(self):
        self.name = input("Ente your name: ")
        self.account_number = input("Enter account number: ")
        self.balance = 0
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Rs. {amount} deposited successfully!")
        else:
            print("Invalid deposit amount!")

    def withdrawal(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount <= self.balance:
            self.balance -= amount
            print(f"Rs. {amount} withdrawn successfully!")
        else:
            print("Insufficient balance!")
    def __str__(self):
        return(
            f"\n----- Account Details -----"
            f"\nAccount_Title: {self.name}"
            f"\nAccount_Number: {self.account_number}"
            f"\nCurrent_Balance: {self.balance}"
        )

account = BankAccount()

deposit_amount = float(input("Enter deposit amount: "))
account.deposit(deposit_amount)

withdrawal_amount = float(input("Enter withdrawal amount: "))
account.withdrawal(withdrawal_amount)

print(account)