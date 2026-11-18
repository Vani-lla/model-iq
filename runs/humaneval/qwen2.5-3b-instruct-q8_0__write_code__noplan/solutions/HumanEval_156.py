def int_to_mini_roman(number):
    if number in [1, 4, 5, 9, 10, 40, 50, 90, 100, 400, 500, 900, 1000]:
        return str(number)
    roman_numerals = [(1000, 'm'), (900, 'cm'), (500, 'd'), (400, 'cd'), (100, 'c'), (90, 'xc'), (50, 'l'), (40, 'xl'), (10, 'x'), (9, 'ix'), (5, 'v'), (4, 'iv'), (1, 'i')]
    result = []
    for value, numeral in roman_numerals:
        while number >= value:
            result.append(numeral)
            number -= value
    return ''.join(result)