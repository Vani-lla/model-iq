def tri(n):
    if n == 1:
        return [3]
    elif n % 2 == 0:
        return [3] + [1 + i / 2 for i in range(n)]
    else:
        trib = tri(n - 1) + tri(n - 2) + tri(n + 1)
        return [3] + [1 + i / 2 for i in range(n - 1)] + [trib]