class VendingMachine:
    def __init__(self):
        self.inventory = {}
        self.balance = 0

    def add_item(self, item_name, price, quantity):
        self.inventory[item_name] = {'price': price, 'quantity': quantity}

    def insert_coin(self, amount):
        self.balance += amount
        return self.balance

    def purchase_item(self, item_name):
        if item_name not in self.inventory:
            return False
        if self.inventory[item_name]['quantity'] == 0:
            return False
        self.balance -= self.inventory[item_name]['price']
        self.inventory[item_name]['quantity'] -= 1
        return self.balance

    def restock_item(self, item_name, quantity):
        if item_name not in self.inventory:
            return False
        self.inventory[item_name]['quantity'] += quantity
        return True

    def display_items(self):
        if not self.inventory:
            return False
        items_list = [f'{item} - ${price} [{quantity}]' for item, details in self.inventory.items()]
        return items_list
