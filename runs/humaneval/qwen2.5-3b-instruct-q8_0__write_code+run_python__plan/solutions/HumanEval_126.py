def run_python(snippet):
    import ast
    tree = ast.parse(snippet)
    return eval(compile(tree.body[0], '', 'exec'))





def is_sorted(lst):
    if len(lst) <= 1:
        return True
    for i in range(len(lst) - 1):
        if lst[i] > lst[i + 1]:
            return False
    return True