class ExpressionCalculator:
    def __init__(self):
        self.postfix_stack = deque()
        self.operat_priority = [0, 3, 2, 1, -1, 1, 0, 2]

    def prepare(self, expression):
        transformed_expression = ExpressionCalculator.transform(expression)
        postfix_stack = deque()
        operator_stack = deque()
        for char in transformed_expression:
            if char.isdigit() or char == '.':
                postfix_stack.append(char)
            elif char == '(':
                operator_stack.append(char)
            elif char == ')':
                while operator_stack[-1] != '(':
                    postfix_stack.append(operator_stack.pop())
                operator_stack.pop()
            else:
                while operator_stack and self.compare(char, operator_stack[-1]):
                    postfix_stack.append(operator_stack.pop())
                operator_stack.append(char)
        while operator_stack:
            postfix_stack.append(operator_stack.pop())
        self.postfix_stack = list(postfix_stack)

    def is_operator(self, c):
        return c in {'+', '-', '*', '/', '(', ')', '%'}

    def compare(self, cur, peek):
        if peek == '(' or cur == ')':
            return False
        return self.operat_priority[self.is_operator(peek)] >= self.operat_priority[self.is_operator(cur)]

    @staticmethod
    def _calculate(first_value, second_value, current_op):
        if current_op == '+':
            return float(first_value) + float(second_value)
        elif current_op == '-':
            return float(first_value) - float(second_value)
        elif current_op == '*':
            return float(first_value) * float(second_value)
        elif current_op == '/':
            return float(first_value) / float(second_value)
        elif current_op == '%':
            return float(first_value) % float(second_value)

    @staticmethod
    def transform(expression):
        expression = expression.replace(' ', '')
        return expression

    def calculate(self, expression):
        self.prepare(expression)
        result = float(self.postfix_stack[0])
        for i in range(1, len(self.postfix_stack), 2):
            result = self._calculate(result, self.postfix_stack[i], self.postfix_stack[i-1])
        return result
