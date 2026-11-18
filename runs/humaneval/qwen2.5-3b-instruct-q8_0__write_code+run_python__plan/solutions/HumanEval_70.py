def strange_sort_list(lst):
    # Initialize an empty result list.
    result = []

    # While there are elements in the list:
    while lst:
        # Append the minimum element of the list to the result list.
        result.append(min(lst))
        # Remove the minimum element from the list.
        lst.remove(min(lst))
        # Append the maximum element of the list to the result list.
        result.append(max(lst))
        # Remove the maximum element from the list.
        lst.remove(max(lst))

    # Return the result list.
    return result