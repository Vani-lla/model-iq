def pairs_sum_to_zero(l):
    unique_elements = set()
    for num in l:
        if -num in unique_elements:
            return True
        unique_elements.add(num)
    return False