def max_element(l: list):
    if not l:
        raise ValueError('The list is empty')
    max_value = l[0]
    for element in l[1:]:
        if element > max_value:
            max_value = element
    return max_value