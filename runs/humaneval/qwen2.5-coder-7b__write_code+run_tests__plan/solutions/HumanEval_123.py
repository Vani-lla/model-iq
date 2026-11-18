def get_odd_collatz(n):
    # Generate the Collatz sequence for n
    collatz_sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        collatz_sequence.append(n)

    # Extract the odd numbers from the sequence
    odd_numbers = [num for num in collatz_sequence if num % 2 != 0]

    # Sort the odd numbers in increasing order
    odd_numbers.sort()

    return odd_numbers
