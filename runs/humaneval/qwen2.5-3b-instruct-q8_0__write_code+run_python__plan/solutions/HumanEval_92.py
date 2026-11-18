def run_python(snippet):
    import ast
    tree = ast.parse(snippet)
    return eval(compile(tree.body[0], filename='', mode='exec'))




def any_int(x, y, z):
    # Check if all inputs are integers
    if not all(isinstance(i, int) for i in [x, y, z]):
        return False
    # Check if any one of the numbers is equal to the sum of the other two
    return x == y + z or y == x + z or z == x + z