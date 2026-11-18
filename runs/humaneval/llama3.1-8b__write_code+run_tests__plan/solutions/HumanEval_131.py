def digits(n):
    # Convert integer to list of digits
    digits_list = [int(i) for i in str(n)]

    # Filter out even digits
    odd_digits = [i for i in digits_list if i % 2 != 0]

    # Calculate product of odd digits
    product = 1
    for i in odd_digits:
        product *= i

    return product