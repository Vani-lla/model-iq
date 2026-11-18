def add(lst):
    sum_even_at_odd_indices = 0
    for i in range(len(lst)):
        if i % 2 == 1 and lst[i] % 2 == 0:
            sum_even_at_odd_indices += lst[i]
    return sum_even_at_odd_indices
