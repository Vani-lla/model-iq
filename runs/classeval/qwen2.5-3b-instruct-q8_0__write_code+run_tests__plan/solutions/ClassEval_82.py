class StockPortfolioTracker:
    def __init__(self, cash_balance):
        self.portfolio = []
        self.cash_balance = cash_balance

    def add_stock(self, stock):
        self.portfolio.append(stock)

    def remove_stock(self, stock):
        self.portfolio.remove(stock)

    def buy_stock(self, stock, quantity):
        if self.cash_balance >= quantity * stock['price']:
            self.cash_balance -= quantity * stock['price']
            self.add_stock(stock)
            return True
        return False

    def sell_stock(self, stock, quantity):
        if quantity <= stock['quantity']:
            self.cash_balance += quantity * stock['price']
            stock['quantity'] -= quantity
            return True
        return False

    def calculate_portfolio_value(self):
        total_value = 0
        for stock in self.portfolio:
            total_value += stock['price'] * stock['quantity']
        return total_value

    def get_portfolio_summary(self):
        total_value = self.calculate_portfolio_value()
        stock_values = [{'name': stock['name'], 'value': stock['price'] * stock['quantity']} for stock in self.portfolio]
        return total_value, stock_values

    def get_stock_value(self, stock):
        return stock['price'] * stock['quantity']