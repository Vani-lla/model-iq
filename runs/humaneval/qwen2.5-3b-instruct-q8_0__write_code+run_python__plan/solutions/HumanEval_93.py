def encode(message):
    encoded_message = ''
    for char in message:
        if char.lower() in 'aeiou':
            if char == 'a':
                encoded_message += 'w'
            elif char == 'e':
                encoded_message += 'y'
            elif char == 'i':
                encoded_message += 'b'
            elif char == 'o':
                encoded_message += 'q'
            elif char == 'u':
                encoded_message += 'g'
        else:
            encoded_message += char.swapcase()
    return encoded_message