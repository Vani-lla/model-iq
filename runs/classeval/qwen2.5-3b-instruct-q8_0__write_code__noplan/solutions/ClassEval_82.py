class StockPortfolioTracker:
    def __init__(self, cash_balance):
        self.portfolio = []
        self.cash_balance = cash_balance

    def add_stock(self, stock):
        self.portfolio.append(stock)

    def remove_stock(self, stock):
        self.portfolio = [s for s in self.portfolio if s != stock]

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
        return sum(s['price'] * s['quantity'] for s in self.portfolio) + self.cash_balance

    def get_portfolio_summary(self):
        portfolio_value = self.calculate_portfolio_value()
        stock_values = [{'name': s['name'], 'value': s['price'] * s['quantity']} for s in self.portfolio]
        return portfolio_value, stock_values

    def get_stock_value(self, stock):
        for s in self.portfolio:
            if s['name'] == stock['name']:
                return s['price'] * s['quantity']
        return 0.0