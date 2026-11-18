def sort_third(l: list):
    third_elements = sorted(l[i] for i in range(len(l)) if i % 3 == 0)
    return [third_elements.pop(0) if i % 3 == 0 else elem for i, elem in enumerate(l)]