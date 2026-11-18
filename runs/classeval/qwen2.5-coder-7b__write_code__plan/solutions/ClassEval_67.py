class Order:
    def __init__(self):
        self.menu = []
        self.selected_dishes = []
        self.sales = {}

    def add_dish(self, dish):
        if dish['dish'] in [m['dish'] for m in self.menu] and dish['count'] > 0:
            if dish['dish'] in [sd['dish'] for sd in self.selected_dishes]:
                for sd in self.selected_dishes:
                    if sd['dish'] == dish['dish']:
                        sd['count'] += dish['count']
            else:
                self.selected_dishes.append(dish)
            for m in self.menu:
                if m['dish'] == dish['dish']:
                    m['count'] -= dish['count']
            return True
        return False

    def calculate_total(self):
        total = 0
        for sd in self.selected_dishes:
            for m in self.menu:
                if sd['dish'] == m['dish']:
                    total += sd['count'] * m['price'] * (1 - self.sales.get(sd['dish'], 0))
        return total

    def checkout(self):
        if self.selected_dishes:
            return self.calculate_total()
        return False