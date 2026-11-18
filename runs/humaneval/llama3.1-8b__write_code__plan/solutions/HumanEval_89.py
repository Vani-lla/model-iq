import string

def encrypt(s):
    alphabet = string.ascii_lowercase
    rotation = 4
    rotated_alphabet = alphabet[rotation:] + alphabet[:rotation]
    table = str.maketrans(alphabet, rotated_alphabet)
    return s.translate(table)
