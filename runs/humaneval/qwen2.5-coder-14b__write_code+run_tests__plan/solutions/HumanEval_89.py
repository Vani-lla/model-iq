def encrypt(s):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shift = 4
    encrypted_string = ''
    for char in s:
        if char.isalpha():
            index = alphabet.index(char.lower())
            new_index = (index + shift) % 26
            new_char = alphabet[new_index]
            if char.isupper():
                new_char = new_char.upper()
            encrypted_string += new_char
        else:
            encrypted_string += char
    return encrypted_string