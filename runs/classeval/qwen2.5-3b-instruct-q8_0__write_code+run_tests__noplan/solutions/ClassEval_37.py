class EncryptionUtils:
    def __init__(self, key):
        self.key = key

    def caesar_cipher(self, plaintext, shift):
        ciphertext = []
        for char in plaintext:
            if char.isalpha():
                shift_amount = shift % 26
                if char.islower():
                    base = ord('a')
                else:
                    base = ord('A')
                new_char = chr((ord(char) - base + shift_amount) % 26 + base)
                ciphertext.append(new_char)
            else:
                ciphertext.append(char)
        return ''.join(ciphertext)

    def vigenere_cipher(self, plaintext):
        ciphertext = []
        key_index = 0
        key = self.key * (len(plaintext) // len(self.key)) + self.key[:len(plaintext) % len(self.key)]
        for char in plaintext:
            if char.isalpha():
                shift_amount = ord(key[key_index]) - ord('a')
                if char.islower():
                    base = ord('a')
                else:
                    base = ord('A')
                new_char = chr((ord(char) - base + shift_amount) % 26 + base)
                ciphertext.append(new_char)
                key_index = (key_index + 1) % len(key)
            else:
                ciphertext.append(char)
        return ''.join(ciphertext)

    def rail_fence_cipher(self, plain_text, rails):
        fence = [''] * rails
        row = 0
        direction = 1
        for char in plain_text:
            fence[row] += char
            row += direction
            if row == rails - 1 or row == 0:
                direction = -direction
        return ''.join(fence)