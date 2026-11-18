def encode(message):
    encoded_message = ""
    vowels = "aeiouAEIOU"
    for char in message:
        if char.isalpha():
            swapped_char = char.swapcase()
            if swapped_char in vowels:
                if swapped_char.islower():
                    new_char = chr(((ord(swapped_char) - ord('a') + 2) % 26) + ord('a'))
                else:
                    new_char = chr(((ord(swapped_char) - ord('A') + 2) % 26) + ord('A'))
                encoded_message += new_char
            else:
                encoded_message += swapped_char
        else:
            encoded_message += char
    return encoded_message