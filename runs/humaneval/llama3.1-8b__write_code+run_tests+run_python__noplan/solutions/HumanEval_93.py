def encode(message):
    vowels = 'aeiouAEIOU'
    result = ''
    for char in message:
        if char in vowels:
            result += chr(ord(char) + 2)
        else:
            result += char.swapcase()
    return result