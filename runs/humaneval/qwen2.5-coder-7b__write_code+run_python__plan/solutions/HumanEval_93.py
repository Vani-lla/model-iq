def encode(message):
    def swap_case(char):
        if char.islower():
            return char.upper()
        else:
            return char.lower()

    def replace_vowel(char):
        vowels = 'aeiouAEIOU'
        if char in vowels:
            index = vowels.index(char)
            return chr((index + 2) % 26 + ord('a') if char.islower() else ord('A'))
        else:
            return char

    encoded_message = ''
    for char in message:
        if char.isalpha():
            encoded_message += replace_vowel(swap_case(char))
        else:
            encoded_message += char

    return encoded_message
