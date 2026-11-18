import numpy as np

def next_smallest(lst):
    # Check if the list is empty
    if len(lst) == 0:
        return None

    # Remove duplicates
    lst = np.unique(lst)

    # Sort the list
    lst = sorted(lst)

    # Check if the list has at least two elements
    if len(lst) < 2:
        return None

    # Return the 2nd smallest element
    return lst[1]
