def tri(n):
    if n == 1:
        return [3]
    elif n == 2:
        return [3, 2]
    elif n == 3:
        return [3, 2, 8]
    else:
        result = [3, 2, 8]
        for i in range(3, n + 1):
            if i % 2 == 0:
                result.append(1 + i / 2)
            else:
                result.append(result[i - 1] + result[i - 2] + result[i + 1])
        return result