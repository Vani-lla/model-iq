import collections
from decimal import Decimal


class ExpressionCalculator:
    def __init__(self):
        self.postfix_stack = collections.deque()
        self.operat_priority = [0, 3, 2, 1, -1, 1, 0, 2]

    @staticmethod
def is_operator(c):
        return c in {'+', '-', '*', '/', '(', ')', '%'}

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

    def compare(self, cur, peek):
        return self.operat_priority[self.is_operator(cur)] >= self.operat_priority[self.is_operator(peek)]

    @staticmethod
def transform(expression):
        return expression.replace(' ', '')

    def prepare(self, expression):
        expression = self.transform(expression)
        output = collections.deque()
        operators = collections.deque()
        i = 0
        while i < len(expression):
            if expression[i].isdigit():
                j = i
                while j < len(expression) and expression[j].isdigit():
                    j += 1
                output.append(expression[i:j])
                i = j
            elif expression[i] == '(':
                operators.append(expression[i])
                i += 1
            elif expression[i] == ')':
                while operators and operators[-1] != '(':  # pop until '('
                    output.append(operators.pop())
                operators.pop()  # pop '('
                i += 1
            else:
                while operators and self.compare(expression[i], operators[-1]):
                    output.append(operators.pop())
                operators.append(expression[i])
                i += 1
        while operators:
            output.append(operators.pop())
        self.postfix_stack = output

    def calculate(self, expression):
        self.prepare(expression)
        stack = collections.deque()
        for token in self.postfix_stack:
            if self.is_operator(token):
                second_value = stack.pop()
                first_value = stack.pop()
                result = self._calculate(first_value, second_value, token)
                stack.append(result)
            else:
                stack.append(token)
        return float(stack.pop())
