def vowels_count(s):
    vowels = set('aeiou')
    count = 0
    if s and s[-1] == 'y' or s[-1] == 'Y':
        count += 1
    for char in s:
        if char in vowels:
            count += 1
    return count