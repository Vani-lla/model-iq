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
        def is_operator(c):
            return c in self.operators

        def is_number(c):
            return c.isdigit() or c == '.'

        def greater_precedence(op1, op2):
            return self.precedence(op1) > self.precedence(op2)

        operand_stack = []
        operator_stack = []
        i = 0
        while i < len(expression):
            if expression[i] == ' ':
                i += 1
                continue
            if is_number(expression[i]):
                num = 0
                while i < len(expression) and is_number(expression[i]):
                    num = num * 10 + float(expression[i])
                    i += 1
                operand_stack.append(num)
                i -= 1
            elif is_operator(expression[i]):
                while (operator_stack and
                       greater_precedence(operator_stack[-1], expression[i])):
                    operand_stack, operator_stack = self.apply_operator(operand_stack, operator_stack)
                operator_stack.append(expression[i])
            i += 1

        while operator_stack:
            operand_stack, operator_stack = self.apply_operator(operand_stack, operator_stack)

        return operand_stack[0] if operand_stack else None

    def precedence(self, operator):
        if operator == '^':
            return 3
        elif operator in '*/':
            return 2
        elif operator in '+-':
            return 1
        else:
            return 0

    def apply_operator(self, operand_stack, operator_stack):
        right = operand_stack.pop()
        left = operand_stack.pop()
        operator = operator_stack.pop()
        result = self.operators[operator](left, right)
        operand_stack.append(result)
        return operand_stack, operator_stack