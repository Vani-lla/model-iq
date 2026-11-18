def encode(message):
    encoded_message = ''
    vowels = 'aeiou'
    for char in message:
        if char.isalpha():
            if char.lower() in vowels:
                encoded_message += chr(((ord(char.lower()) - 97 + 2) % 26) + 97)
            else:
                encoded_message += char.swapcase()
        else:
            encoded_message += char
    return encoded_message

print(encode('test'))
print(encode('This is a message'))