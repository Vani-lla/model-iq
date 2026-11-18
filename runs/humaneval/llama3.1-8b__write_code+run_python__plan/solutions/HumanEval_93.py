import string

def swap_case(s):
    return s.swapcase()

def replace_vowel(s):
    vowels = 'aeiouAEIOU'
    result = ''
    for char in s:
        if char in vowels:
            result += string.ascii_lowercase[string.ascii_lowercase.index(char) + 2]
        else:
            result += char
    return result

def encode(message):
    return replace_vowel(swap_case(message))