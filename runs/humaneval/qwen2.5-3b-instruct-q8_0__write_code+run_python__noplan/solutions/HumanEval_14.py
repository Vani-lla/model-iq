def run_python(snippet):
    import ast
    tree = ast.parse(snippet, mode='exec')
    exec(compile(tree.body[0], filename='', mode='exec'))
    return locals()