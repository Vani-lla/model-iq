def sort_even(l: list):
    even_elements = sorted([l[i] for i in range(1, len(l), 2)])
    result = []
    even_index = 0
    for i in range(len(l)):
        if i % 2 == 0:
            result.append(even_elements[even_index])
            even_index += 1
        else:
            result.append(l[i])
    return result