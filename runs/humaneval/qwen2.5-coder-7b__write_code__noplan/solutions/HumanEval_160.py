import operator

def do_algebra(operator, operand):
    # Initialize the result with the first operand
    result = operand[0]

    # Iterate through the operators and operands to build and evaluate the expression
    for i in range(len(operator)):
        if operator[i] == '+':
            result += operand[i + 1]
        elif operator[i] == '-':
            result -= operand[i + 1]
        elif operator[i] == '*':
            result *= operand[i + 1]
        elif operator[i] == '//':
            result //= operand[i + 1]
        elif operator[i] == '**':
            result **= operand[i + 1]

    return result