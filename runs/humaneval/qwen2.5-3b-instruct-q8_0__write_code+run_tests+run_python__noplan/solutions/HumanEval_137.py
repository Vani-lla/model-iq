def compare_one(a, b):
    try:
        a = float(a)
        b = float(b)
    except ValueError:
        return None
    if a > b:
        return a
    else:
        return b
