def next_smallest(lst):
    # Check if the list is empty, if so, return None.
    if not lst:
        return None

    # Sort the list in ascending order.
    lst.sort()

    # Check if the list has only one unique element, if so, return None.
    if len(set(lst)) == 1:
        return None

    # Return the second element in the sorted list.
    return lst[1]