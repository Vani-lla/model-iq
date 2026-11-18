def unique(l: list):
    unique_elements = []
    for element in l:
        if element not in unique_elements:
            unique_elements.append(element)
    unique_elements.sort()
    return unique_elements
