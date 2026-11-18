def sort_third(l: list):
    result = []
    for i, value in enumerate(l):
        if i % 3 == 0:
            result.append(sorted([value] + [l[j] for j in range(len(l)) if j % 3 == 0]))
        else:
            result.append(value)
    return result