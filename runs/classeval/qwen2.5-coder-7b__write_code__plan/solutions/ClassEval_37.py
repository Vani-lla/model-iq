class EncryptionUtils:
    def __init__(self, key):
        self.key = key

    def caesar_cipher(self, plaintext, shift):
        ciphertext = ''
        for char in plaintext:
            if char.isalpha():
                shift_amount = shift % 26
                if char.islower():
                    ciphertext += chr((ord(char) - ord('a') + shift_amount) % 26 + ord('a'))
                else:
                    ciphertext += chr((ord(char) - ord('A') + shift_amount) % 26 + ord('A'))
            else:
                ciphertext += char
        return ciphertext

    def vigenere_cipher(self, plaintext):
        key = self.key
        key_length = len(key)
        key_as_int = [ord(i) for i in key]
        plaintext_int = [ord(i) for i in plaintext]
        ciphertext_int = []
        for i in range(len(plaintext_int)):
            value = (plaintext_int[i] + key_as_int[i % key_length]) % 26
            ciphertext_int.append(value)
        ciphertext = ''.join([chr(i + 65) for i in ciphertext_int])
        return ciphertext

    def rail_fence_cipher(self, plaintext, rails):
        rail = ['' for i in range(rails)]
        dir_down = False
        row = 0
        for i in range(len(plaintext)):
            rail[row] += plaintext[i]
            if row == 0 or row == rails - 1:
                dir_down = not dir_down
            row += 1 if dir_down else -1
        result = ''
        for i in range(rails):
            result += rail[i]
        return result