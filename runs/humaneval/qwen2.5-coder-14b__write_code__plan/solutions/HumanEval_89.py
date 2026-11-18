def encrypt(s):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shift = 4
    result = ''
    
    for char in s:
        if char.isalpha():  # Ensure the character is a letter
            index = alphabet.index(char)
            new_index = (index + shift) % 26
            result += alphabet[new_index]
        else:
            result += char  # Non-alphabetic characters are not changed
    
    return result