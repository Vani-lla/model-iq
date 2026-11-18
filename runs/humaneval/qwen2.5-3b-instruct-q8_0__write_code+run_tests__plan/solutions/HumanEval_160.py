def do_algebra(operator, operand):
    # Validate the input lists to ensure they meet the specified conditions.
    if len(operator) != len(operand) - 1:
        raise ValueError('The length of operator list is not equal to the length of operand list minus one.')
    if not all(isinstance(x, int) and x >= 0 for x in operand):
        raise ValueError('Operand is a list of non-negative integers.')
    if not isinstance(operator, list) or not all(isinstance(op, str) for op in operator):
        raise ValueError('Operator list has to be a list of strings.')

    # Construct the algebraic expression from the operator and operand lists.
    expression = str(operand[0])
    for i in range(1, len(operand)):
        expression += ' ' + operator[i-1] + ' ' + str(operand[i])

    # Evaluate the constructed algebraic expression.
    result = eval(expression)

    return result
