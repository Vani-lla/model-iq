import operator

def do_algebra(operator, operand):
    return eval(''.join(str(op) for op in operand), {'__builtins__': None}, {'+': operator.add, '-': operator.sub, '*': operator.mul, '//': operator.floordiv, '**': operator.pow})
