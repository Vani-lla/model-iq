def do_algebra(operator, operand):
    # Validate the input lists to ensure they meet the specified conditions.
    if len(operator) != len(operand) - 1 or not all(isinstance(x, int) for x in operand) or not all(isinstance(x, str) for x in operator) or not operator or not operand:
        raise ValueError('Invalid input')

    # Initialize a variable to store the result of the algebraic expression.
    result = operand[0]

    # Iterate through the operator list and operand list simultaneously.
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

    # Return the final result.
    return result
