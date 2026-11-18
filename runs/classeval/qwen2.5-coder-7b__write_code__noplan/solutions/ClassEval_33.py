class DiscountStrategy:
    def __init__(self, customer, cart, promotion=None):
        self.customer = customer
        self.cart = cart
        self.promotion = promotion
        self.total()

    def total(self):
        total_cost = sum(item['quantity'] * item['price'] for item in self.cart)
        if self.promotion:
            total_cost -= self.promotion(self)
        self.total_cost = total_cost
        return total_cost

    def due(self):
        return self.total_cost

    @staticmethod
    def FidelityPromo(order):
        if order.customer['fidelity'] > 1000:
            return order.total_cost * 0.05
        return 0

    @staticmethod
    def BulkItemPromo(order):
        for item in order.cart:
            if item['quantity'] >= 20:
                return item['quantity'] * item['price'] * 0.10
        return 0

    @staticmethod
    def LargeOrderPromo(order):
        if len(set(item['product'] for item in order.cart)) >= 10:
            return order.total_cost * 0.07
        return 0