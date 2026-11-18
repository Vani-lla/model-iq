import binascii

def solve(N):
    # Convert the integer N to binary
    binary_str = bin(N)[2:]
    # Calculate the sum of digits
    sum_of_digits = sum(int(digit) for digit in binary_str)
    # Convert the sum to binary
    binary_sum = bin(sum_of_digits)[2:]
    return binary_sum
