# 19. Implement __str__() in a Product class.

class Products:
    def __init__(self, name, price, qty):
        self.name = name
        self.price = price
        self.qty = qty

    def __str__(self):
        return(
            f"\nProduct name: {self.name}"
            f"\nPrice per item Rs: {self.price}"
            f"\nQuantity: {self.qty}"
        )

product1 = Products("Book", 230, 19)
product2 = Products("Coat", 1725, 11)
product3 = Products("Cap", 550, 30)
print(product1)
print(product2)
print(product3)