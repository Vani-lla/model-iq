def make_a_pile(n):
    result = []
    for i in range(1, n + 1):
        if n % 2 == 0:
            result.append(i * 2)
        else:
            result.append(i * 2 - 1)
    return result