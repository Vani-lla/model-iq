def simplify(x, n):
    # Parse the input strings to extract the numerator and denominator
    x_parts = x.split('/')
    n_parts = n.split('/')

    # Convert the parsed numerators and denominators to integers
    x_numerator = int(x_parts[0])
    x_denominator = int(x_parts[1])
    n_numerator = int(n_parts[0])
    n_denominator = int(n_parts[1])

    # Multiply the numerators and denominators of x and n
    result_numerator = x_numerator * n_numerator
    result_denominator = x_denominator * n_denominator

    # Check if the resulting fraction is a whole number
    if result_denominator == 1:
        return True
    else:
        return False