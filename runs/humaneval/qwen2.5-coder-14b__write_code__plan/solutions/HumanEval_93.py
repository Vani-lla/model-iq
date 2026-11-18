def encode(message):
    encoded_message = ""
    vowels = "aeiouAEIOU"
    shift = 2

    for char in message:
        if char.isalpha():
            # Swap case
            swapped_char = char.swapcase()
            # Check if it's a vowel and replace if necessary
            if swapped_char in vowels:
                # Find the new character 2 places ahead
                if swapped_char.islower():
                    new_char = chr((ord(swapped_char) - ord('a') + shift) % 26 + ord('a'))
                else:
                    new_char = chr((ord(swapped_char) - ord('A') + shift) % 26 + ord('A'))
                encoded_message += new_char
            else:
                encoded_message += swapped_char
        else:
            encoded_message += char

    return encoded_message