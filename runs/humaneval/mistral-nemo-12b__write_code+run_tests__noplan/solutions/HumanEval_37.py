def sort_even(l: list):
    even_nums = sorted([l[i] for i in range(0, len(l), 2)])
    for i in range(0, len(l), 2):
        l[i] = even_nums.pop(0)
    return l

print(sort_even([1, 2, 3]))
print(sort_even([5, 6, 3, 4]))