def solution(lst):
    # Initialize the sum to 0
    total_sum = 0

    # Iterate through the list with index and value
    for index, value in enumerate(lst):
        # Check if the index is even and the value is odd
        if index % 2 == 0 and value % 2 != 0:
            total_sum += value

    # Return the total sum of odd elements in even positions
    return total_sum