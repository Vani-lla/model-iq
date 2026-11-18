def encode(message):
    encoded_message = ''
    vowels = 'aeiou'
    for char in message:
        if char.isalpha():
            if char.lower() in vowels:
                new_char = chr(((ord(char.lower()) - 97 + 2) % 26) + 97)
            else:
                new_char = char.swapcase()
            encoded_message += new_char
        else:
            encoded_message += char
    return encoded_message


print(encode('test'))
print(encode('This is a message'))