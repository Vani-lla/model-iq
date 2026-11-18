def sort_third(l: list):
    third = sorted(l[i] for i in range(len(l)) if i % 3 == 0)
    return [third.pop(0) if i % 3 == 0 else v for i, v in enumerate(l)]