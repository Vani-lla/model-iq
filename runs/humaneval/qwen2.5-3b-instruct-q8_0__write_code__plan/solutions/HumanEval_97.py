def multiply(a, b):
    # Extract the unit digit of both numbers a and b
    unit_digit_a = a % 10
    unit_digit_b = b % 10

    # Multiply the unit digits of a and b
    product = unit_digit_a * unit_digit_b

    # Return the product of the unit digits
    return product