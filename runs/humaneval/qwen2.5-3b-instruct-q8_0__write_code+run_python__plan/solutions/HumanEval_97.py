def multiply(a, b):
    # Extract the unit digit of both input integers.
    unit_digit_a = a % 10
    unit_digit_b = b % 10

    # Multiply the extracted unit digits.
    product = unit_digit_a * unit_digit_b

    # Return the product.
    return product