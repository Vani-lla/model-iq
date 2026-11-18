def encode(message):
    encoded_message = ''
    vowels = 'aeiou'
    for char in message:
        if char.lower() in vowels:
            # Replace vowel with the letter 2 places ahead
            new_char = chr((ord(char.lower()) - ord('a') + 2) % 26 + ord('a'))
            encoded_message += new_char.upper() if char.isupper() else new_char.lower()
        else:
            # Swap case for non-vowel characters
            encoded_message += char.swapcase()
    return encoded_message