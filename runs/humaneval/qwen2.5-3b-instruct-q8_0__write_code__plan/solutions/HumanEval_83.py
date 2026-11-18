def starts_one_ends(n):
    # Initialize a counter to keep track of numbers that start or end with 1.
    count = 0

    # Iterate through all n-digit numbers.
    for num in range(10**(n-1), 10**n):
        # Check if the number starts or ends with 1.
        if str(num)[0] == '1' or str(num)[-1] == '1':
            count += 1

    # Return the counter after checking all numbers.
    return count