def pairs_sum_to_zero(l):
    # Iterate through the list and check for pairs that sum to zero
    for i in range(len(l)):
        for j in range(i + 1, len(l)):
            if l[i] + l[j] == 0:
                return True
    return False
