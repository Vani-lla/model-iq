class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_item(self, item, price, quantity=1):
        if item in self.items:
            self.items[item]['quantity'] += quantity
        else:
            self.items[item] = {'price': price, 'quantity': quantity}

    def remove_item(self, item, quantity=1):
        if item in self.items:
            if self.items[item]['quantity'] > quantity:
                self.items[item]['quantity'] -= quantity
            elif self.items[item]['quantity'] == quantity:
                del self.items[item]
            else:
                raise ValueError('Not enough quantity to remove')

    def view_items(self) -> dict:
        return self.items

    def total_price(self) -> float:
        return sum(item['price'] * item['quantity'] for item in self.items.values())