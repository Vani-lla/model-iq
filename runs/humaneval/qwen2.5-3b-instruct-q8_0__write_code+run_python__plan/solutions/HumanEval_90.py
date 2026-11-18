def next_smallest(lst):
    # Check if the list is empty
    if not lst:
        return None
    # Sort the list
    lst.sort()
    # Check if the list has at least two unique elements
    if len(set(lst)) < 2:
        return None
    # Return the second element
    return lst[1]