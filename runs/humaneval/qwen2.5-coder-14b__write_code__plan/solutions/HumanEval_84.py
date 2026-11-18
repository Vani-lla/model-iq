def solve(N):
    # Step 1: Convert the integer N to a string
    N_str = str(N)
    
    # Step 2: Calculate the sum of the digits of N
    digit_sum = sum(int(digit) for digit in N_str)
    
    # Step 3: Convert the sum of the digits to a binary string
    binary_sum = bin(digit_sum)[2:]  # [2:] to remove the '0b' prefix
    
    # Step 4: Return the binary string
    return binary_sum