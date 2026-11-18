def do_algebra(operator, operand):
    if len(operator) != len(operand) - 1:
        raise ValueError('The length of operator list must be one less than the length of operand list.')
    
    result = operand[0]
    for i, op in enumerate(operator):
        if op == '+':
            result += operand[i + 1]
        elif op == '-':
            result -= operand[i + 1]
        elif op == '*':
            result *= operand[i + 1]
        elif op == '//':
            result //= operand[i + 1]
        elif op == '**':
            result **= operand[i + 1]
        else:
            raise ValueError(f'Unsupported operator: {op}')
    
    return result