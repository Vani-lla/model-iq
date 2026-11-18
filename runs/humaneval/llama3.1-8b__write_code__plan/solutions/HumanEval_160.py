import operator

def do_algebra(operator, operand):
    # Validate input lists
    if len(operator) != len(operand) - 1:
        raise ValueError('Invalid input lists')

    # Check for invalid operators
    valid_operators = ['+', '-', '*', '//', '**']
    for op in operator:
        if op not in valid_operators:
            raise ValueError('Invalid operator')

    # Check for invalid operands
    for num in operand:
        if not isinstance(num, int) or num < 0:
            raise ValueError('Invalid operand')

    # Build the algebraic expression
    expression = ''
    for i in range(len(operator)):
        expression += str(operand[i]) + operator[i] + ' ' if i < len(operator) - 1 else str(operand[i])

    # Evaluate the expression
    try:
        result = eval(expression)
    except Exception as e:
        raise ValueError('Invalid expression')

    return result