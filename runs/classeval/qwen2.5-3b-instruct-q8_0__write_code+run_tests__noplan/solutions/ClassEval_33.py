class DiscountStrategy:
    def __init__(self, customer, cart, promotion=None):
        self.customer = customer
        self.cart = cart
        self.promotion = promotion
        self.total()

    def total(self):
        total_cost = sum(item['quantity'] * item['price'] for item in self.cart)
        return total_cost

    def due(self):
        if self.promotion:
            discount = self.promotion(self)
            return self.total() - discount
        return self.total()

    @staticmethod
    def FidelityPromo(order):
        if order.customer['fidelity'] >= 1000:
            return order.total() * 0.05
        return 0.0

    @staticmethod
    def BulkItemPromo(order):
        total_quantity = sum(item['quantity'] for item in order.cart)
        if total_quantity >= 20:
            return order.total() * 0.1
        return 0.0

    @staticmethod
    def LargeOrderPromo(order):
        unique_products = set(item['product'] for item in order.cart)
        if len(unique_products) >= 10:
            return order.total() * 0.07
        return 0.0