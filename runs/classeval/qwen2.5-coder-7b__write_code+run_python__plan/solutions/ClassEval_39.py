import collections
from decimal import Decimal


class ExpressionCalculator:
    def __init__(self):
        self.postfix_stack = collections.deque()
        self.operat_priority = [0, 3, 2, 1, -1, 1, 0, 2]

    def calculate(self, expression):
        postfix = self.prepare(expression)
        return self._calculate_postfix(postfix)

    def prepare(self, expression):
        tokens = self.transform(expression)
        output = collections.deque()
        operator_stack = collections.deque()
        for token in tokens:
            if self.is_operator(token):
                while operator_stack and self.compare(token, operator_stack[-1]):
                    output.append(operator_stack.pop())
                operator_stack.append(token)
            else:
                output.append(token)
        while operator_stack:
            output.append(operator_stack.pop())
        return output

    @staticmethod
    def is_operator(c):
        return c in {'+', '-', '*', '/', '(', ')', '%'}

    def compare(self, cur, peek):
        return self.operat_priority[self.is_operator(cur)] >= self.operat_priority[self.is_operator(peek)]

    @staticmethod
    def _calculate_postfix(postfix):
        stack = collections.deque()
        for token in postfix:
            if ExpressionCalculator.is_operator(token):
                second_value = stack.pop()
                first_value = stack.pop()
                result = ExpressionCalculator._calculate(first_value, second_value, token)
                stack.append(result)
            else:
                stack.append(Decimal(token))
        return stack.pop()

    @staticmethod
    def transform(expression):
        return expression.replace(' ', '')

    @staticmethod
    def _calculate(first_value, second_value, current_op):
        first_value = Decimal(first_value)
        second_value = Decimal(second_value)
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

# Example usage
expression_calculator = ExpressionCalculator()
print(expression_calculator.calculate("2 + 3 * 4"))  # Output: 14.0
