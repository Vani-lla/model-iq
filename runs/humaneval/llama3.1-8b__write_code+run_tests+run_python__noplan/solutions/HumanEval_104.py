def unique_digits(x):
    return sorted([i for i in x if all(d % 2 != 0 for d in str(i))])