def generate_integers(a, b):
    # Determine the range of integers between a and b, inclusive
    if a > b:
        a, b = b, a
    range_of_integers = range(a, b + 1)

    # Filter out the even digits from this range
    even_digits = [num for num in range_of_integers if num % 2 == 0]

    # Sort the filtered even digits in ascending order
    even_digits.sort()

    # Return the sorted list of even digits
    return even_digits
