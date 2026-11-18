import collections
import decimal
from collections import deque


class ExpressionCalculator:
    def __init__(self):
        self.postfix_stack = deque()
        self.operat_priority = [0, 3, 2, 1, -1, 1, 0, 2]

    def calculate(self, expression):
        postfix = self.prepare(expression)
        return self._calculate_postfix(postfix)

    def prepare(self, expression):
        transformed = self.transform(expression)
        return self._infix_to_postfix(transformed)

    @staticmethod
    def is_operator(c):
        return c in {'+', '-', '*', '/', '(', ')', '%'}

    def compare(self, cur, peek):
        return self.operat_priority[self._get_operator_index(cur)] >= self.operat_priority[self._get_operator_index(peek)]

    @staticmethod
    def _calculate(first_value, second_value, current_op):
        first_value = decimal.Decimal(first_value)
        second_value = decimal.Decimal(second_value)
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

    def _infix_to_postfix(self, expression):
        output = deque()
        operator_stack = deque()
        for char in expression:
            if self.is_operator(char):
                while operator_stack and self.compare(char, operator_stack[-1]):
                    output.append(operator_stack.pop())
                operator_stack.append(char)
            else:
                output.append(char)
        while operator_stack:
            output.append(operator_stack.pop())
        return ''.join(output)

    def _calculate_postfix(self, postfix):
        stack = deque()
        for char in postfix:
            if self.is_operator(char):
                second_value = stack.pop()
                first_value = stack.pop()
                result = self._calculate(first_value, second_value, char)
                stack.append(result)
            else:
                stack.append(char)
        return float(stack.pop())
