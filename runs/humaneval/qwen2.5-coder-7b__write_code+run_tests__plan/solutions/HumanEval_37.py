def sort_even(l: list):
    # Extract the elements at even indices
    even_elements = [l[i] for i in range(0, len(l), 2)]
    # Sort the extracted elements
    even_elements.sort()
    # Merge the sorted even-index elements back into their original positions
    for i, value in enumerate(even_elements):
        l[i * 2] = value
    # Return the modified list
    return l
