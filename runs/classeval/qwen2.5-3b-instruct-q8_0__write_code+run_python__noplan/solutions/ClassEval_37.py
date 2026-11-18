class EncryptionUtils:
    def __init__(self, key):
        self.key = key

    def caesar_cipher(self, plaintext, shift):
        ciphertext = []
        for char in plaintext:
            if char.isalpha():
                shift_amount = shift % 26
                if char.islower():
                    new_char = chr(((ord(char) - ord('a') + shift_amount) % 26) + ord('a'))
                else:
                    new_char = chr(((ord(char) - ord('A') + shift_amount) % 26) + ord('A'))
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
                    new_char = chr(((ord(char) - ord('a') + shift_amount) % 26) + ord('a'))
                else:
                    new_char = chr(((ord(char) - ord('A') + shift_amount) % 26) + ord('A'))
                ciphertext.append(new_char)
                key_index += 1
            else:
                ciphertext.append(char)
        return ''.join(ciphertext)

    def rail_fence_cipher(self, plaintext, rails):
        fence = [''] * rails
        row = 0
        direction = 1
        for char in plaintext:
            fence[row] += char
            row += direction
            if row == rails - 1 or row == 0:
                direction = -direction
        return ''.join(fence)