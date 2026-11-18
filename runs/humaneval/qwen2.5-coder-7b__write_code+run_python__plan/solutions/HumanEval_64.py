def vowels_count(s):
    vowels = 'aeiouAEIOU'
    count = 0
    for char in s:
        if char in vowels or (char == 'y' and char == s[-1]):
            count += 1
    return count
