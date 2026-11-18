def encrypt(s):
    # Define the function encrypt that takes a string as an argument and returns a string encrypted with the alphabet being rotated.
    # The alphabet should be rotated in a manner such that the letters shift down by two multiplied to two places.
    # For example:
    # encrypt('hi') returns 'lm'
    # encrypt('asdfghjkl') returns 'ewhjklnop'
    # encrypt('gf') returns 'kj'
    # encrypt('et') returns 'ix'
    encrypted = ''
    for c in s:
        if c.isalpha():
            shift = 2 * 2  # Rotate by two places
            if c.islower():
                new_char = chr(((ord(c) - ord('a') + shift) % 26) + ord('a'))
            else:
                new_char = chr(((ord(c) - ord('A') + shift) % 26) + ord('A'))
            encrypted += new_char
        else:
            encrypted += c
    return encrypted