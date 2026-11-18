def int_to_mini_roman(number):
    roman_numerals = ['m', 'cm', 'd', 'cd', 'c', 'xc', 'l', 'xl', 'x', 'ix', 'v', 'iv', 'i']
    roman = ''
    i = 0
    while number > 0:
        if number >= 1000:
            number -= 1000
            roman += 'm'
        elif number >= 900:
            number -= 900
            roman += 'cm'
        elif number >= 500:
            number -= 500
            roman += 'd'
        elif number >= 400:
            number -= 400
            roman += 'cd'
        elif number >= 100:
            number -= 100
            roman += 'c'
        elif number >= 90:
            number -= 90
            roman += 'xc'
        elif number >= 50:
            number -= 50
            roman += 'l'
        elif number >= 40:
            number -= 40
            roman += 'xl'
        elif number >= 10:
            number -= 10
            roman += 'x'
        elif number >= 9:
            number -= 9
            roman += 'ix'
        elif number >= 5:
            number -= 5
            roman += 'v'
        elif number >= 4:
            number -= 4
            roman += 'iv'
        else:
            number -= 1
            roman += 'i'
    return roman.lower()