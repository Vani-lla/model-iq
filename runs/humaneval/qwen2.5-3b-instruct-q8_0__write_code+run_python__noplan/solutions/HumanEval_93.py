def encode(message):
    encoded_message = ''
    vowels = 'aeiou'
    for char in message:
        if char.lower() in vowels:
            new_char = chr((ord(char.lower()) - ord('a') + 2) % 26 + ord('a'))
            encoded_message += new_char.upper() if char.isupper() else new_char.lower()
        else:
            encoded_message += char.swapcase() if char.isalpha() else char
    return encoded_message