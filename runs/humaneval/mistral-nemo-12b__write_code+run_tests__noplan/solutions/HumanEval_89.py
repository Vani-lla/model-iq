def encrypt(s):
    result = ''
    for char in s:
        if char.isalpha():
            shift = 2 * 2
            new_char = chr(((ord(char) - ord('a') + shift) % 26) + ord('a'))
            result += new_char
        else:
            result += char
    return result

print(encrypt('hi'))
print(encrypt('asdfghjkl'))
print(encrypt('gf'))
print(encrypt('et'))