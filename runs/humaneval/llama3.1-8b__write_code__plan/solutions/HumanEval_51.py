import string

def remove_vowels(text):
    vowels = set(string.ascii_lowercase)
    return ''.join([char for char in text if char.lower() not in vowels])
