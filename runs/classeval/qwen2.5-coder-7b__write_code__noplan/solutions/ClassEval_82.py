class StockPortfolioTracker:
    def __init__(self, cash_balance):
        self.portfolio = []
        self.cash_balance = cash_balance

    def add_stock(self, stock):
        self.portfolio.append(stock)

    def remove_stock(self, stock):
        self.portfolio.remove(stock)

    def buy_stock(self, stock, quantity):
        if self.cash_balance >= stock['price'] * quantity:
            self.cash_balance -= stock['price'] * quantity
            self.portfolio.append({'name': stock['name'], 'price': stock['price'], 'quantity': quantity})
            return True
        return False

    def sell_stock(self, stock, quantity):
        for s in self.portfolio:
            if s['name'] == stock['name'] and s['quantity'] >= quantity:
                self.cash_balance += stock['price'] * quantity
                s['quantity'] -= quantity
                if s['quantity'] == 0:
                    self.portfolio.remove(s)
                return True
        return False

    def calculate_portfolio_value(self):
        return sum(s['price'] * s['quantity'] for s in self.portfolio)

    def get_portfolio_summary(self):
        total_value = self.calculate_portfolio_value()
        summary = [{'name': s['name'], 'value': s['price'] * s['quantity']} for s in self.portfolio]
        return total_value, summary

    def get_stock_value(self, stock):
        for s in self.portfolio:
            if s['name'] == stock['name']:
                return s['price'] * s['quantity']
        return 0