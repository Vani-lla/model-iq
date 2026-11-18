def encode(message):
    encoded_message = ''
    vowels = 'aeiou'
    for char in message:
        if char.lower() in vowels:
            index = vowels.index(char.lower())
            new_char = chr((ord('a') + index + 2) % 26 + ord('a'))
        elif char.isupper():
            new_char = char.lower()
        else:
            new_char = char.upper()
        encoded_message += new_char
    return encoded_message