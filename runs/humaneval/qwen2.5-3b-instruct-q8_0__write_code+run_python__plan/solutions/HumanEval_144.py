def simplify(x, n):
    # Split the input strings x and n into numerator and denominator
    x_parts = x.split('/')
    n_parts = n.split('/')

    # Convert the numerators and denominators from strings to integers
    x_num = int(x_parts[0])
    x_den = int(x_parts[1])
    n_num = int(n_parts[0])
    n_den = int(n_parts[1])

    # Multiply the numerators and denominators separately
    result_num = x_num * n_num
    result_den = x_den * n_den

    # Check if the resulting denominator is 1, indicating a whole number
    if result_den == 1:
        return True
    else:
        return False