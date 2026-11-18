import math

def largest_smallest_integers(lst):
    if not lst:
        return (None, None)
    negative_integers = [num for num in lst if num < 0]
    positive_integers = [num for num in lst if num > 0]
    largest_negative = None if not negative_integers else max(negative_integers)
    smallest_positive = None if not positive_integers else min(positive_integers)
    return (largest_negative, smallest_positive)