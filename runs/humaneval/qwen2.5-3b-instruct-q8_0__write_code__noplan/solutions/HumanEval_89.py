def encrypt(s):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    encrypted = []
    for char in s:
        if char in alphabet:
            index = (alphabet.index(char) + (len(alphabet) * 2)) % len(alphabet)
            encrypted.append(alphabet[index])
        else:
            encrypted.append(char)
    return ''.join(encrypted)