def median(l: list):
    # List of steps:
    # 1. Sort the list
    # 2. Check if the length of the list is odd or even
    # 3. Return the middle element if the length is odd
    # 4. Return the average of the two middle elements if the length is even
    l_sorted = sorted(l)
    n = len(l)
    if n % 2 == 1:
        return l_sorted[n // 2]
    else:
        return (l_sorted[n // 2 - 1] + l_sorted[n // 2]) / 2
    