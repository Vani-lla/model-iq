def pairs_sum_to_zero(l):
    # Initialize an empty set to store unique elements
    unique_elements = set()

    # Iterate through the list
    for num in l:
        # Check if its negation exists in the set
        if -num in unique_elements:
            return True
        # If not, add the element to the set
        unique_elements.add(num)

    # If no such pair is found after the loop, return False
    return False