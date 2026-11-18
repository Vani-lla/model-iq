def sort_third(l: list):
    third = sorted(l[i] for i in range(len(l)) if i % 3 == 0)
    return [third.pop(0) if i % 3 == 0 else l[i] for i in range(len(l))]

print(sort_third([1, 2, 3]))
print(sort_third([5, 6, 3, 4, 8, 9, 2]))