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
                shifted_index = (ord(char) - base + shift_amount) % 26
                ciphertext.append(chr(shifted_index + base))
            else:
                ciphertext.append(char)
        return ''.join(ciphertext)

    def vigenere_cipher(self, plaintext):
        ciphertext = []
        key_index = 0
        key_length = len(self.key)
        for char in plaintext:
            if char.isalpha():
                shift = self.key[key_index % key_length].lower() - 'a'
                if char.islower():
                    base = ord('a')
                else:
                    base = ord('A')
                shifted_index = (ord(char) - base + shift) % 26
                ciphertext.append(chr(shifted_index + base))
                key_index += 1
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