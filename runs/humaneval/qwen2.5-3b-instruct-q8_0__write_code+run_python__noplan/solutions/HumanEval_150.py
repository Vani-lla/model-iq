def x_or_y(n, x, y):
    if all(n % i != 0 for i in range(2, int(n**0.5) + 1)):
        return x
    else:
        return y