def add(lst):
    sum_even = 0
    for i in range(1, len(lst), 2):
        if lst[i] % 2 == 0:
            sum_even += lst[i]
    return sum_even
