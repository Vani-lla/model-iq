def make_a_pile(n):
    result = []
    for i in range(1, n + 1):
        if n % 2 != 0:
            stones = n + 2 * i
        else:
            stones = n + 2 * i - 1
        result.append(stones)
    return result