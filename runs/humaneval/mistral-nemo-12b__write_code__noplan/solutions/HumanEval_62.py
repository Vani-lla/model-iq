def derivative(xs: list):
    return [i * (index + 1) for i, index in zip(xs[1:], range(1, len(xs)))]