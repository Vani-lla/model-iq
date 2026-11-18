def vowels_count(s):
    count = 0
    vowels = {'a', 'e', 'i', 'o', 'u'}
    if s[-1] == 'y' or s[-1] == 'Y':
        count += 1
    for char in s:
        if char.lower() in vowels:
            count += 1
    return count