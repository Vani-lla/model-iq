def int_to_mini_roman(number):
    # Create a dictionary mapping integers to their corresponding Roman numeral symbols.
    roman_numerals = {
        1000: 'm', 900: 'cm', 500: 'd', 400: 'cd', 100: 'c', 90: 'xc', 50: 'l', 40: 'xl', 10: 'x', 9: 'ix', 5: 'v', 4: 'iv', 1: 'i',
    }

    # Initialize an empty string to store the result.
    result = ''

    # Iterate through the dictionary in descending order of the integers.
    for integer, symbol in roman_numerals.items():
        # While the integer is less than or equal to the input number, subtract the integer from the input number and append the corresponding Roman numeral symbol to the result string.
        while number >= integer:
            result += symbol
            number -= integer

    # Return the result string.
    return result