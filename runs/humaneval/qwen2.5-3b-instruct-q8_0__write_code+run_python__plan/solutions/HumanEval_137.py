def compare_one(a, b):
    # Convert both input values to float if they are strings.
    a_float = float(a) if isinstance(a, str) else a
    b_float = float(b) if isinstance(b, str) else b

    # Compare the two values.
    if a_float == b_float:
        return None
    elif a_float > b_float:
        return a_float
    else:
        return b_float