def sort_third(l: list):
    indices_to_sort = [i for i in range(len(l)) if i % 3 == 0]
    sorted_values = sorted(l[i] for i in indices_to_sort)
    l_sorted = l.copy()
    for idx, value in zip(indices_to_sort, sorted_values):
        l_sorted[idx] = value
    return l_sorted