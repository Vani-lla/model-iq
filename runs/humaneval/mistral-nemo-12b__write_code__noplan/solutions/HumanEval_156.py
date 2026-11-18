def int_to_mini_roman(number):
    roman_numerals = {1000: 'm', 900: 'cm', 500: 'd', 400: 'cd', 100: 'c', 90: 'xc', 50: 'l', 40: 'xl', 10: 'x', 9: 'ix', 5: 'v', 4: 'iv', 1: 'i'}
    result = ''
    for value, numeral in roman_numerals.items():
        while number >= value:
            result += numeral
            number -= value
    return result.lower()

# Test cases
print(int_to_mini_roman(19))  # Expected output: 'xix'
print(int_to_mini_roman(152))  # Expected output: 'clii'
print(int_to_mini_roman(426))  # Expected output: 'cdxxvi'