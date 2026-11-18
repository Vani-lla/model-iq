def sort_even(l: list):
    even_indices_elements = [l[i] for i in range(0, len(l), 2)]
    even_indices_elements.sort()
    l_prime = l.copy()
    even_index = 0
    for i in range(0, len(l), 2):
        l_prime[i] = even_indices_elements[even_index]
        even_index += 1
    return l_prime