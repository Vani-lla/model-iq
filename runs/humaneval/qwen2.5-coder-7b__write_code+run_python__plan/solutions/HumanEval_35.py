def max_element(l: list):
    if not l:
        return None
    max_elem = l[0]
    for num in l:
        if num > max_elem:
            max_elem = num
    return max_elem
