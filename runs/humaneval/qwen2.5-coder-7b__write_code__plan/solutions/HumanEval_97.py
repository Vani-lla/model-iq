def multiply(a, b):
    # Extract the unit digit of the first integer
    unit_digit_a = a % 10
    # Extract the unit digit of the second integer
    unit_digit_b = b % 10
    # Multiply the two unit digits
    result = unit_digit_a * unit_digit_b
    # Return the result
    return result