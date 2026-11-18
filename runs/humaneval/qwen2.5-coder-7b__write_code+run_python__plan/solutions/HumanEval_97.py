def multiply(a, b):
    # Extract the unit digit of the first integer a
    unit_digit_a = a % 10
    # Extract the unit digit of the second integer b
    unit_digit_b = b % 10
    # Multiply the two unit digits together
    result = unit_digit_a * unit_digit_b
    # Return the result of the multiplication
    return result