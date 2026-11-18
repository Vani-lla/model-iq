import string

def get_closest_vowel(word):
    vowels = set(string.ascii_letters)
    word = word[::-1]
    for i in range(len(word) - 1):
        if word[i] in vowels and word[i + 1] not in vowels and word[i - 1] not in vowels:
            return word[i]
    return ""
