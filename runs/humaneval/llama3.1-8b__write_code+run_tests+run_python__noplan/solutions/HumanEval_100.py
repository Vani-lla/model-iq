def make_a_pile(n):
    result = []
    current = n
    for i in range(n):
        if n % 2 == 0:
            current += 2
        else:
            current += 1
        result.append(current)
    return result