def make_a_pile(n):
    result = [n]
    i = n
    while len(result) < n:
        if i % 2 == 0:
            result.append(i + 2)
        else:
            result.append(i + 1)
        i += 1
    return result