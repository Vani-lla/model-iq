def encode(message):
    vowels = 'aeiou'
    shifted_vowels = 'cgikmo'
    encoded_message = ''

    for char in message:
        if char.isalpha():
            if char.islower():
                char = char.upper()
            else:
                char = char.lower()

            if char in vowels:
                index = vowels.index(char.lower())
                char = shifted_vowels[index].upper() if char.isupper() else shifted_vowels[index]

        encoded_message += char

    return encoded_message
