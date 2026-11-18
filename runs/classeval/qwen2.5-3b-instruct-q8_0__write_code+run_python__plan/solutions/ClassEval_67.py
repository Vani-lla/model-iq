class Order:
    def __init__(self):
        self.menu = []
        self.selected_dishes = []
        self.sales = {}

    def add_dish(self, dish):
        if dish['count'] <= 0:
            return False
        if dish['dish'] in self.selected_dishes:
            for item in self.selected_dishes:
                if item['dish'] == dish['dish']:
                    item['count'] += dish['count']
        else:
            self.selected_dishes.append(dish)
        for item in self.menu:
            if item['dish'] == dish['dish']:
                item['count'] -= dish['count']
        return True

    def calculate_total(self):
        total = 0
        for item in self.selected_dishes:
            total += item['price'] * item['count'] * self.sales.get(item['dish'], 1)
        return total

    def checkout(self):
        if not self.selected_dishes:
            return False
        return self.calculate_total()