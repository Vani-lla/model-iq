def run_python(snippet):
    import ast
    tree = ast.parse(snippet)
    return eval(compile(tree, filename='<ast>', mode='exec'))
