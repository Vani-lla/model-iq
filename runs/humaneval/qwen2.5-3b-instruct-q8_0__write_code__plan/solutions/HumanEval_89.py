def encrypt(s):
    result = ''
    for char in s:
        if char.isalpha():
            base = ord('a') if char.islower() else ord('A')
            offset = 2 * 2  # 2 * 2 = 4
            shifted = chr((ord(char) - base + offset) % 26 + base)
            result += shifted
        else:
            result += char
    return result