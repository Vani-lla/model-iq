def solve(N):
    # Convert the integer N to its binary representation
    binary_representation = bin(N)[2:]

    # Calculate the sum of the digits of the binary representation
    digit_sum = sum(int(digit) for digit in binary_representation)

    # Convert the sum back to its binary representation
    binary_sum = bin(digit_sum)[2:]

    # Return the binary representation of the sum as a string
    return binary_sum
