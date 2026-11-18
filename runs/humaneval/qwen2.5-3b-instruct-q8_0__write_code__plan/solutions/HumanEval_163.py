def is_even(n):
    return n % 2 == 0

def generate_integers(a, b):
    even_digits = []
    for num in range(a, b + 1):
        if is_even(num):
            even_digits.append(num)
    return even_digits