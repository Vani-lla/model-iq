def sort_even(l: list):
    # Create an empty list to store the sorted even-indexed elements
    sorted_evens = []

    # Iterate through the original list, collecting even-indexed elements into a new list
    for i in range(0, len(l), 2):
        sorted_evens.append(l[i])

    # Sort the list of even-indexed elements
    sorted_evens.sort()

    # Iterate through the original list again, placing the sorted even-indexed elements back into their original positions
    for i in range(1, len(l), 2):
        l[i] = sorted_evens.pop(0)

    return l