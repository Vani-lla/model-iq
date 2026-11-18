def tri(n):
    if n == 0:
        return [1]
    elif n == 1:
        return [1, 3]
    elif n == 2:
        return [1, 3, 2]
    else:
        sequence = tri(n - 1)
        sequence.append(1 + (n / 2) if n % 2 == 0 else sum(sequence[-3:]))
        return sequence
