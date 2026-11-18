def tri(n):
    if n == 1:
        return [3]
    elif n == 2:
        return [1, 3]
    else:
        tribo = [1, 3]
        for i in range(2, n + 1):
            if i % 2 == 0:
                tribo.append(1 + i // 2)
            else:
                tribo.append(tribo[i - 1] + tribo[i - 2] + tribo[i + 1])
        return tribo
