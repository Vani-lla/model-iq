from collections import deque


class ExpressionCalculator:
    def __init__(self):
        self.postfix_stack = deque()
        self.operat_priority = [0, 3, 2, 1, -1, 1, 0, 2]

    def calculate(self, expression):
        postfix = self.transform(expression)
        return self._calculate_postfix(postfix)

    def prepare(self, expression):
        postfix = self.transform(expression)
        self.postfix_stack = deque(postfix.split())

    @staticmethod
    def is_operator(c):
        return c in {'+', '-', '*', '/', '(', ')', '%'}

    def compare(self, cur, peek):
        return self.operat_priority[self.operat_priority.index(cur)] >= self.operat_priority[self.operat_priority.index(peek)]

    @staticmethod
    def _calculate(first_value, second_value, current_op):
        first_value = float(first_value)
        second_value = float(second_value)
        if current_op == '+':
            return first_value + second_value
        elif current_op == '-':
            return second_value - first_value
        elif current_op == '*':
            return first_value * second_value
        elif current_op == '/':
            return second_value / first_value
        elif current_op == '%':
            return second_value % first_value

    @staticmethod
    def transform(expression):
        output = []
        operators = deque()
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
        return ' '.join(output)

    def _calculate_postfix(self, postfix):
        stack = deque()
        for token in postfix.split():
            if self.is_operator(token):
                second_value = stack.pop()
                first_value = stack.pop()
                result = self._calculate(first_value, second_value, token)
                stack.append(result)
            else:
                stack.append(token)
        return stack.pop()