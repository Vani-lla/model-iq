class StockPortfolioTracker:
    def __init__(self, cash_balance):
        self.portfolio = []
        self.cash_balance = cash_balance

    def add_stock(self, stock):
        self.portfolio.append(stock)

    def remove_stock(self, stock):
        for s in self.portfolio:
            if s['name'] == stock['name']:
                self.portfolio.remove(s)
                return True
        return False

    def buy_stock(self, stock, quantity):
        if self.cash_balance >= quantity * stock['price']:
            self.cash_balance -= quantity * stock['price']
            self.add_stock(stock)
            return True
        return False

    def sell_stock(self, stock, quantity):
        for s in self.portfolio:
            if s['name'] == stock['name']:
                if s['quantity'] >= quantity:
                    s['quantity'] -= quantity
                    self.cash_balance += quantity * s['price']
                    return True
                else:
                    return False
        return False

    def calculate_portfolio_value(self):
        total_value = 0
        for s in self.portfolio:
            total_value += s['quantity'] * s['price']
        return total_value

    def get_portfolio_summary(self):
        total_value = self.calculate_portfolio_value()
        summary = [{'name': s['name'], 'value': s['quantity'] * s['price']} for s in self.portfolio]
        return total_value, summary

    def get_stock_value(self, stock):
        for s in self.portfolio:
            if s['name'] == stock['name']:
                return s['quantity'] * s['price']
        return 0