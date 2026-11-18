def derivative(xs: list):
    result = []
    for i, x in enumerate(xs):
        if i == 0:
            continue
        result.append(x * i)
    return result