import operator

def do_algebra(operator, operand):
    if len(operator) != len(operand) - 1:
        raise ValueError('Invalid input lengths')
    if not all(isinstance(x, int) and x >= 0 for x in operand):
        raise ValueError('Operand list must contain non-negative integers')
    if not operator:
        raise ValueError('Operator list must have at least one element')
    if len(operand) < 2:
        raise ValueError('Operand list must have at least two elements')

    def recursive_operation(ops, opsnds):
        if not ops:
            return opsnds[-1]
        op = ops[0]
        opnds = opsnds[:1] + opsnds[1:]
        if op == '+':
            return operator.add(recursive_operation(ops[1:], opsnds[1:]), opsnds[0])
        elif op == '-':
            return operator.sub(recursive_operation(ops[1:], opsnds[1:]), opsnds[0])
        elif op == '*':
            return operator.mul(recursive_operation(ops[1:], opsnds[1:]), opsnds[0])
        elif op == '//':
            return operator.floordiv(recursive_operation(ops[1:], opsnds[1:]), opsnds[0])
        elif op == '**':
            return operator.pow(recursive_operation(ops[1:], opsnds[1:]), opsnds[0])
        else:
            raise ValueError('Invalid operator')

    return recursive_operation(operator, operand)