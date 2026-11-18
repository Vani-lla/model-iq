class ExpressionCalculator:
    def __init__(self):
        self.postfix_stack = deque()
        self.operat_priority = [0, 3, 2, 1, -1, 1, 0, 2]

    def calculate(self, expression):
        postfix_expression = self.transform(expression)
        self.prepare(postfix_expression)
        result = 0.0
        while self.postfix_stack:
            result = self._calculate(result, self.postfix_stack.pop(), self.operat_priority[self.postfix_stack.pop()])
        return result

    def prepare(self, expression):
        stack = []
        for char in expression:
            if char.isdigit() or char == '.':
                stack.append(char)
            elif char == '(':
                stack.append(char)
            elif char == ')':
                while stack and stack[-1] != '(':
                    self.postfix_stack.append(stack.pop())
                stack.pop()
            elif self.is_operator(char):
                while stack and self.compare(char, stack[-1]):
                    self.postfix_stack.append(stack.pop())
                stack.append(char)
        while stack:
            self.postfix_stack.append(stack.pop())

    @staticmethod
    def is_operator(c):
        return c in {'+', '-', '*', '/', '(', ')', '%'}

    def compare(self, cur, peek):
        if peek == '(' or cur == ')':
            return False
        if peek == '%' and cur in {'+', '-', '*', '/'}:
            return True
        return ExpressionCalculator.operat_priority[self.operat_priority.index(cur)] >= ExpressionCalculator.operat_priority[self.operat_priority.index(peek)]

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
        stack = []
        for char in expression:
            if char.isdigit() or char == '.':
                stack.append(char)
            elif char in {'+', '-', '*', '/', '(', ')', '%'}:
                while stack and stack[-1] in {'+', '-', '*', '/', '%'}:
                    stack.append(stack.pop())
                stack.append(char)
        return ''.join(stack)