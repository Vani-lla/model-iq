def encrypt(s):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    rotation = 4
    rotated_alphabet = alphabet[rotation:] + alphabet[:rotation]
    result = ''
    for char in s:
        if char.isalpha():
            index = alphabet.index(char)
            result += rotated_alphabet[index]
        else:
            result += char
    return result