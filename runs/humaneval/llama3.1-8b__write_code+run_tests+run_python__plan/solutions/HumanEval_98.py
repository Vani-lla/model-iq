def count_upper(s):
    def is_uppercase_vowel(c):
        return c in 'AEIOU'

    def is_even_index(i):
        return i % 2 == 0

    count = 0
    for i, c in enumerate(s):
        if is_even_index(i) and is_uppercase_vowel(c):
            count += 1
    return count