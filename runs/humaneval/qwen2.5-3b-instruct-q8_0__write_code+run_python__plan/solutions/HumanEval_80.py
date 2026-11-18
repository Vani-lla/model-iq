def run_python(snippet):
    import ast
    tree = ast.parse(snippet)
    return eval(compile(tree.body[0], filename='', mode='exec'))