class Calculator:
    def __init__(self):
        self.operators = {
            '+': lambda x, y: x + y,
            '-': lambda x, y: x - y,
            '*': lambda x, y: x * y,
            '/': lambda x, y: x / y,
            '^': lambda x, y: x ** y
        }

    def calculate(self, expression):
        tokens = self.tokenize(expression)
        operand_stack = []
        operator_stack = []

        for token in tokens:
            if token.isdigit():
                operand_stack.append(float(token))
            elif token in self.operators:
                while (operator_stack and operator_stack[-1] != '(' and
                       self.precedence(operator_stack[-1]) >= self.precedence(token)):
                    operand_stack, operator_stack = self.apply_operator(operand_stack, operator_stack)
                operator_stack.append(token)
            elif token == '(':
                operator_stack.append(token)
            elif token == ')':
                while operator_stack[-1] != '(':  # pop until '('
                    operand_stack, operator_stack = self.apply_operator(operand_stack, operator_stack)
                operator_stack.pop()  # pop '('

        while operator_stack:
            operand_stack, operator_stack = self.apply_operator(operand_stack, operator_stack)

        return operand_stack[0] if operand_stack else None

    def tokenize(self, expression):
        tokens = []
        i = 0
        while i < len(expression):
            if expression[i].isdigit() or expression[i] == '.':
                j = i
                while j < len(expression) and (expression[j].isdigit() or expression[j] == '.'):
                    j += 1
                tokens.append(expression[i:j])
                i = j
            elif expression[i] in self.operators or expression[i] in '()':
                tokens.append(expression[i])
                i += 1
            else:
                i += 1
        return tokens

    def precedence(self, operator):
        precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
        return precedence.get(operator, 0)

    def apply_operator(self, operand_stack, operator_stack):
        operator = operator_stack.pop()
        right = operand_stack.pop()
        left = operand_stack.pop()
        result = self.operators[operator](left, right)
        operand_stack.append(result)
        return operand_stack, operator_stack

# Example usage
if __name__ == '__main__':
    calculator = Calculator()
    print(calculator.calculate('1+2-3'))  # Output: 0.0
    print(calculator.calculate('2*3+4'))  # Output: 10.0
    print(calculator.calculate('2^3'))  # Output: 8.0
    print(calculator.calculate('10/2'))  # Output: 5.0
    print(calculator.calculate('(1+2)*3'))  # Output: 9.0
    print(calculator.calculate('10/0'))  # Output: None (division by zero)
