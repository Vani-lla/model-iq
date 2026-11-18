def encode(message):
    encoded_message = ''
    vowels = 'aeiou'
    for char in message:
        if char.lower() in vowels:
            new_char = chr((ord(char.lower()) - 97 + 2) % 26 + 97).upper()
        elif char.isalpha():
            new_char = chr((ord(char) - 65 + 2) % 26 + 65 if char.isupper() else (ord(char) - 97 + 2) % 26 + 97)
        else:
            new_char = char
        encoded_message += new_char
    return encoded_message