def compare_one(a, b):
    try:
        a = float(a)
        b = float(b)
    except ValueError:
        pass
    if a == b:
        return None
    elif type(a) == type(b):
        return max(a, b)
    else:
        if type(a) == str:
            return str(max(a, b))
        else:
            return max(a, b)