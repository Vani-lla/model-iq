def unique_digits(x):
    def has_even_digit(n):
        return any(digit in '02468' for digit in str(n))
    return sorted(filter(lambda n: not has_even_digit(n), x))