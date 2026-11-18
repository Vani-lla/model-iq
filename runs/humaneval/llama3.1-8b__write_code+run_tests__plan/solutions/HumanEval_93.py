import string

def swap_case(message):
    return message.swapcase()

def replace_vowel(message):
    vowels = 'aeiouAEIOU'
    result = ''
    for char in message:
        if char in vowels:
            result += string.ascii_lowercase[string.ascii_lowercase.index(char) + 2]
        else:
            result += char
    return result

def encode(message):
    return swap_case(message) + replace_vowel(message)
