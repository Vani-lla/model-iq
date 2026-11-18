import operator

def do_algebra(operator, operand):
    if len(operator) != len(operand) - 1 or len(operator) < 1 or len(operand) < 2:
        raise ValueError('Invalid input lists')
    def combine(ops, ops_val, nums):
        if not ops:
            return nums[-1]
        op = ops[0]
        num1 = nums[0]
        num2 = combine(ops[1:], ops_val[op], nums[1:])
        if op == '+':
            return operator.add(num1, num2)
        elif op == '-':
            return operator.sub(num1, num2)
        elif op == '*':
            return operator.mul(num1, num2)
        elif op == '//':
            return operator.floordiv(num1, num2)
        elif op == '**':
            return operator.pow(num1, num2)
        else:
            raise ValueError('Invalid operator')
    return combine(operator, {op: val for op, val in zip(operator, operand)}, operand)
