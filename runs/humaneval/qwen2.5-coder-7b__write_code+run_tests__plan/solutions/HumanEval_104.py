def has_no_even_digit(n):
    return all(int(digit) % 2 != 0 for digit in str(n))

def unique_digits(x):
    filtered_numbers = [num for num in x if has_no_even_digit(num)]
    return sorted(filtered_numbers)
