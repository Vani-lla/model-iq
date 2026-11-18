def encode(message):
    vowels = 'aeiouAEIOU'
    result = ''
    for char in message:
        if char in vowels:
            result += chr(ord(char) + 2)
        elif char.isalpha():
            result += char.swapcase()
        else:
            result += char
    return result