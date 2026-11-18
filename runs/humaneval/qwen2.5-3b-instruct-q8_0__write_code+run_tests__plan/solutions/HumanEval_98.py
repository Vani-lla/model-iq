def count_upper(s):
    counter = 0
    for i in range(0, len(s), 2):
        if s[i] in 'AEIOU':
            counter += 1
    return counter