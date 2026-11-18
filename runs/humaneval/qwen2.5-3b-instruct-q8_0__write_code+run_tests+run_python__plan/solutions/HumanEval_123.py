def get_odd_collatz(n):
    # Initialize an empty list to store odd numbers
    odd_numbers = []

    # Use a while loop to generate the Collatz sequence until 1 is reached
    while n != 1:
        # Check if the current number is odd
        if n % 2 != 0:
            # If odd, append it to the list
            odd_numbers.append(n)
        # If even, divide it by 2
        n = n // 2

    # After the loop, sort the list of odd numbers
    odd_numbers.sort()

    # Return the sorted list
    return odd_numbers