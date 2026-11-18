def encrypt(s):
    shift = 2 * 2  # The shift is 4 places
    result = []
    for char in s:
        if char.isalpha():
            base = ord('a') if char.islower() else ord('A')
            rotated_char = chr((ord(char) - base + shift) % 26 + base)
            result.append(rotated_char)
        else:
            result.append(char)
    return ''.join(result)