class ExpressionCalculator:
    def __init__(self):
        self.postfix_stack = deque()
        self.operat_priority = [0, 3, 2, 1, -1, 1, 0, 2]

    def prepare(self, expression):
        pass

    @staticmethod
    def is_operator(c):
        pass

    def compare(self, cur, peek):
        pass

    @staticmethod
    def _calculate(first_value, second_value, current_op):
        pass

    @staticmethod
    def transform(expression):
        pass

    def calculate(self, expression):
        pass