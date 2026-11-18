def max_element(l: list):
    if not l:
        return None
    max_elem = l[0]
    for num in l:
        if num > max_elem:
            max_elem = num
    return max_elem

# Test cases
assert max_element([1, 2, 3]) == 3
assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123
assert max_element([]) is None
assert max_element([-1, -2, -3, -4]) == -1
assert max_element([10]) == 10
