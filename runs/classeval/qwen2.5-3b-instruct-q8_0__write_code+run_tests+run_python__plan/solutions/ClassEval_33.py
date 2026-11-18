class DiscountStrategy:
    
    def __init__(self, customer, cart, promotion=None):
        
        self.customer = customer
        self.cart = cart
        self.promotion = promotion
        self.total()

    def total(self):
        
        total_cost = 0
        for item in self.cart:
            total_cost += item['quantity'] * item['price']
        return total_cost

    def due(self):
        
        if self.promotion:
            discount = self.promotion(self)
            return self.total() - discount
        else:
            return self.total()

    @staticmethod
    def FidelityPromo(order):
        
        if order.customer['fidelity'] >= 1000:
            return order.total() * 0.05
        else:
            return 0.0

    @staticmethod
    def BulkItemPromo(order):
        
        bulk_items = 0
        for item in order.cart:
            if item['quantity'] >= 20:
                bulk_items += 1
        if bulk_items >= len(order.cart) / 2:
            return order.total() * 0.1
        else:
            return 0.0

    @staticmethod
    def LargeOrderPromo(order):
        
        unique_products = set()
        for item in order.cart:
            unique_products.add(item['product'])
        if len(unique_products) >= 10:
            return order.total() * 0.07
        else:
            return 0.0
