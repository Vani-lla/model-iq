def solve(N):
    # Convert the number to a string to iterate over each digit
    digits = str(N)
    # Initialize the sum of digits
    sum_of_digits = 0
    # Iterate over each character in the string representation of the number
    for char in digits:
        # Convert the character back to an integer and add it to the sum
        sum_of_digits += int(char)
    # Convert the sum of digits to a binary string and return it
    return bin(sum_of_digits)[2:]