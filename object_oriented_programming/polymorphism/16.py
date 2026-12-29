# 17. Implement polymorphism using different payment methods.
class Cash:
    def payment(self, amount):
        print(f"Paid Rs. {amount} using Cash.")

class CreditCard:
    def payment(self, amount):
        print(f"Paid Rs. {amount} using Credit Card.")

class JazzCash:
    def payment(self, amount):
        print(f"Paid Rs. {amount} using JazzCash.")

cash = Cash()
card = CreditCard()
jazzcash = JazzCash()

payments = [cash, card, jazzcash]

for pay in payments:
    pay.payment(4500)
