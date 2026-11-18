def solution(lst):
    # Initialize the sum to 0
    total_sum = 0

    # Iterate through the list with index
    for i, num in enumerate(lst):
        # Check if the index is even and the number is odd
        if i % 2 == 0 and num % 2 != 0:
            total_sum += num

    # Return the total sum of odd elements in even positions
    return total_sum
