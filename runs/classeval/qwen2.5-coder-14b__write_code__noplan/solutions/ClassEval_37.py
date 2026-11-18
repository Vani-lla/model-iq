import string

class EncryptionUtils:
    def __init__(self, key):
        self.key = key

    def caesar_cipher(self, plaintext, shift):
        ciphertext = ''
        for char in plaintext:
            if char.isalpha():
                shift_amount = shift % 26
                if char.islower():
                    start = ord('a')
                else:
                    start = ord('A')
                shifted_char = chr((ord(char) - start + shift_amount) % 26 + start)
                ciphertext += shifted_char
            else:
                ciphertext += char
        return ciphertext

    def vigenere_cipher(self, plaintext):
        key = self.key
        key_length = len(key)
        key_as_int = [ord(i) for i in key]
        plaintext_int = [ord(i) for i in plaintext]
        ciphertext = ''
        for i in range(len(plaintext_int)):
            value = (plaintext_int[i] + key_as_int[i % key_length]) % 26
            ciphertext += chr(value + 65)
        return ciphertext

    def rail_fence_cipher(self, plaintext, rails):
        rail_fence = ['' for _ in range(rails)]
        rail = 0
        direction = 1
        for char in plaintext:
            rail_fence[rail] += char
            rail += direction
            if rail == 0 or rail == rails - 1:
                direction *= -1
        return ''.join(rail_fence)