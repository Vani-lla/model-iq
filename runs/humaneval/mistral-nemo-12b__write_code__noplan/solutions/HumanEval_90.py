def next_smallest(lst):
    smallest = None
    second_smallest = None
    for num in lst:
        if smallest is None or num < smallest:
            second_smallest = smallest
            smallest = num
        elif second_smallest is None or num < second_smallest and num != smallest:
            second_smallest = num
    return second_smallest

