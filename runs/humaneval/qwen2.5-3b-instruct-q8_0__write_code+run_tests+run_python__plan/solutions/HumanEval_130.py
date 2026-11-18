def tri(n):
    if n == 0:
        return [1]
    elif n == 1:
        return [1, 3]
    elif n == 2:
        return [1, 3, 2]
    elif n == 3:
        return [1, 3, 2, 8]
    else:
        sequence = tri(n - 1)
        sequence.append(1 + (n / 2) if n % 2 == 0 else tri(n - 1)[-1] + tri(n - 2)[-1] + tri(n + 1)[-1])
        return sequence