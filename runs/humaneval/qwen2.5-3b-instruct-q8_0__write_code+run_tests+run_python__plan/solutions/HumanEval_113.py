def odd_count(lst):
    result = []
    for string in lst:
        count = sum(int(digit) % 2 for digit in string)
        result.append(f'the number of odd elements {count}n the str{count}ng {count} of the {count}nput.')
    return result