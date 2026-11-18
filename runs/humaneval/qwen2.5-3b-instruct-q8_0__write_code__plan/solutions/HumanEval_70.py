def strange_sort_list(lst):
    # Initialize an empty list to store the result.
    result = []

    # Sort the input list in ascending order.
    sorted_lst = sorted(lst)

    # Initialize an empty list to store the result in the strange order.
    strange_order = []

    # Use a loop to iterate through the sorted list, alternating between picking the smallest and largest remaining elements.
    while sorted_lst:
        # Append the smallest element to the result list, then remove it from the sorted list.
        result.append(sorted_lst.pop(0))
        # Append the largest element to the result list, then remove it from the sorted list.
        result.append(sorted_lst.pop())

    # Continue this process until all elements are placed in the result list.
    return result
