def sort_even(l: list):
    sorted_evens = []
    for i, value in enumerate(l):
        if i % 2 == 0:
            sorted_evens.append(value)
    sorted_evens.sort()
    result = []
    for i, value in enumerate(l):
        if i % 2 == 0:
            result.append(sorted_evens.pop(0))
        else:
            result.append(value)
    return result