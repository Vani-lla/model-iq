import string

def remove_vowels(text):
    return ''.join([char for char in text if char not in string.ascii_lowercase or char in 'bcdfghjklmnpqrstvwxyz'])