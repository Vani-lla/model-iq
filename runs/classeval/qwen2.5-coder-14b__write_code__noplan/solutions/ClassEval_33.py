class DiscountStrategy:
    def __init__(self, customer, cart, promotion=None):
        self.customer = customer
        self.cart = cart
        self.promotion = promotion
        self.total()

    def total(self):
        self._total = sum(item['quantity'] * item['price'] for item in self.cart)
        return self._total

    def due(self):
        if self.promotion:
            discount = self.promotion(self)
            return self._total - discount
        return self._total

    @staticmethod
    def FidelityPromo(order):
        if order.customer['fidelity'] > 1000:
            return order._total * 0.05
        return 0

    @staticmethod
    def BulkItemPromo(order):
        discount = 0
        for item in order.cart:
            if item['quantity'] >= 20:
                discount += item['quantity'] * item['price'] * 0.1
        return discount

    @staticmethod
    def LargeOrderPromo(order):
        if len(order.cart) >= 10:
            return order._total * 0.07
        return 0