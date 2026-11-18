def tri(n):
    if n == 1:
        return [3]
    sequence = [3]
    for i in range(2, n + 1):
        if i % 2 == 0:
            sequence.append(1 + i / 2)
        else:
            next_value = sequence[-1] + sequence[-2] + tri(i + 1)[0]
            sequence.append(next_value)
    return sequence