def encode(message):
    vowels = 'aeiouAEIOU'
    shifted_vowels = {v: chr((ord(v) - 65 + 2) % 26 + 65) if v.isupper() else chr((ord(v) - 97 + 2) % 26 + 97) for v in vowels}

    def swap_case(char):
        return char.lower() if char.isupper() else char.upper()

    def replace_vowel(char):
        if char in vowels:
            return shifted_vowels[char]
        return char

    encoded_message = ''.join(swap_case(replace_vowel(char)) for char in message)
    return encoded_message
