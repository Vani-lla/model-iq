def int_to_mini_roman(number):
    roman_numerals = ['M', 'CM', 'D', 'CD', 'C', 'XC', 'L', 'XL', 'X', 'IX', 'V', 'IV', 'I']
    roman = ''
    i = 0
    while number > 0:
        if number >= int(roman_numerals[i], 16):
            roman += roman_numerals[i]
            number -= int(roman_numerals[i], 16)
        else:
            i += 1
    return roman.lower()
