def generate_integers(a, b):
    # Determine the range of integers between a and b, inclusive
    if a > b:
        a, b = b, a
    # Filter out the even digits from this range
    even_digits = [i for i in range(a, b + 1) if i % 2 == 0]
    # Return the filtered even digits in ascending order
    return even_digits
