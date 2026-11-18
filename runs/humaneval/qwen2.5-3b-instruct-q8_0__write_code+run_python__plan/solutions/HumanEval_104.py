def all_odd_digits(num):
    return all(int(digit) % 2 != 0 for digit in str(num))