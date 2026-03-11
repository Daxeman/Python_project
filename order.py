class Order:
    def __init__(self, product, price, quantity):
        self.product = product
        self.price = price
        self.quantity = quantity

    def calculate_total(self):
        return self.price * self.quantity

    def to_dict(self):
        return {
            "product": self.product,
            "price": self.price,
            "quantity": self.quantity,
            "total": self.calculate_total()
        }
        