def sort_third(l: list):
    indices = [i for i in range(len(l)) if i % 3 == 0]
    values = [l[i] for i in indices]
    values.sort()
    l_prime = l.copy()
    for idx, val in zip(indices, values):
        l_prime[idx] = val
    return l_prime