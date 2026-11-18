class Order:
    def __init__(self):
        self.menu = []
        self.selected_dishes = []
        self.sales = {}

    def add_dish(self, dish):
        for item in self.menu:
            if item['dish'] == dish['dish']:
                if item['count'] >= dish['count']:
                    self.selected_dishes.append(dish)
                    item['count'] -= dish['count']
                    return True
                else:
                    return False
        return False

    def calculate_total(self):
        total = 0
        for dish in self.selected_dishes:
            dish_name = dish['dish']
            price = dish['price']
            count = dish['count']
            sale = self.sales.get(dish_name, 1)
            total += price * count * sale
        return total

    def checkout(self):
        if not self.selected_dishes:
            return False
        return self.calculate_total()