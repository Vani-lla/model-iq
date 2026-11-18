def sort_third(l: list):
    third_indices = [i for i in range(len(l)) if i % 3 == 0]
    third_values = [l[i] for i in third_indices]
    third_values.sort()
    l_prime = l.copy()
    for idx, value in zip(third_indices, third_values):
        l_prime[idx] = value
    return l_prime