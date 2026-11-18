from collections import deque
class ExpressionCalculator:
    def __init__(self):
        self.postfix_stack = deque()
        self.operat_priority = [0, 3, 2, 1, -1, 1, 0, 2]

    def calculate(self, expression):
        expression = self.transform(expression)
        postfix = self.prepare(expression)
        return self._evaluate_postfix(postfix)

    def prepare(self, expression):
        operator_stack = deque()
        postfix = []
        tokens = expression.split()
        for token in tokens:
            if token.isdigit():
                postfix.append(token)
            elif self.is_operator(token):
                while (operator_stack and
                       self.compare(operator_stack[-1], token)):
                    postfix.append(operator_stack.pop())
                operator_stack.append(token)
        while operator_stack:
            postfix.append(operator_stack.pop())
        return postfix

    @staticmethod
    def is_operator(c):
        return c in {'+', '-', '*', '/', '(', ')', '%'}

    def compare(self, cur, peek):
        return self.operat_priority['+-*/()'.find(cur)] >= self.operat_priority['+-*/()'.find(peek)]

    @staticmethod
    def _calculate(first_value, second_value, current_op):
        first_value = float(first_value)
        second_value = float(second_value)
        if current_op == '+':
            return first_value + second_value
        elif current_op == '-':
            return first_value - second_value
        elif current_op == '*':
            return first_value * second_value
        elif current_op == '/':
            return first_value / second_value
        elif current_op == '%':
            return first_value % second_value

    @staticmethod
    def transform(expression):
        return expression.replace(' ', '')