class Order:
    def __init__(self):
        self.menu = []
        self.selected_dishes = []
        self.sales = {}

    def add_dish(self, dish):
        for item in self.menu:
            if item['dish'] == dish['dish']:
                if item['count'] >= dish['count']:
                    item['count'] -= dish['count']
                    self.selected_dishes.append({'dish': dish['dish'], 'count': dish['count'], 'price': dish['price']})
                    return True
                else:
                    return False
        return False

    def calculate_total(self):
        total = 0
        for dish in self.selected_dishes:
            total += dish['count'] * dish['price'] * (1 - self.sales.get(dish['dish'], 0))
        return total

    def checkout(self):
        if not self.selected_dishes:
            return False
        return self.calculate_total()