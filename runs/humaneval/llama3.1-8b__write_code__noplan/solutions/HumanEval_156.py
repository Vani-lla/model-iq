def int_to_mini_roman(number):
    roman_numerals = ['M', 'CM', 'D', 'CD', 'C', 'XC', 'L', 'XL', 'X', 'IX', 'V', 'IV', 'I']
    roman_numerals_values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    result = ''
    for i in range(len(roman_numerals_values)):
        while number >= roman_numerals_values[i]:
            result += roman_numerals[i]
            number -= roman_numerals_values[i]
    return result.lower()
