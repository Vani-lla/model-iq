def triples_sum_to_zero(l: list):
    # Sort the list
    l.sort()

    # Check for duplicates
    l = list(set(l))

    # Use a two-pointer technique
    for i in range(len(l) - 2):
        left = i + 1
        right = len(l) - 1
        while left < right:
            current_sum = l[i] + l[left] + l[right]
            if current_sum == 0:
                return True
            elif current_sum < 0:
                left += 1
            else:
                right -= 1

    # Handle edge cases
    return False