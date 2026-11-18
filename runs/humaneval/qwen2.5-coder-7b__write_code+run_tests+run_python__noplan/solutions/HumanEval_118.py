import re

def get_closest_vowel(word):
    vowels = 'aeiouAEIOU'
    pattern = r'(?<=[^{}])[{}](?=[^{}])'.format(vowels, vowels, vowels)
    matches = re.findall(pattern, word)
    return ''.join(matches) if matches else ''