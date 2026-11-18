def odd_count(lst):
    result = []
    for i in lst:
        odd_count = sum(int(digit) % 2 for digit in i)
        result.append(f'the number of odd elements {odd_count}n the str{odd_count}ng {odd_count} of the {odd_count}nput.')
    return result