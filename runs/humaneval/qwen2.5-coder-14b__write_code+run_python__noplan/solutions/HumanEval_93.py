def encode(message):
    vowels = 'aeiouAEIOU'
    encoded_message = ''
    for char in message:
        if char.isalpha():
            if char in vowels:
                # Find the vowel and replace it with the letter 2 places ahead
                index = vowels.index(char)
                new_char = chr(((ord(char.lower()) - 97 + 2) % 26) + 97)
                if char.isupper():
                    new_char = new_char.upper()
                encoded_message += new_char
            else:
                # Swap the case of the consonant
                encoded_message += char.swapcase()
        else:
            encoded_message += char
    return encoded_message