class EncryptionUtils:
    def __init__(self, key):
        self.key = key

    def caesar_cipher(self, plaintext, shift):
        result = []
        for char in plaintext:
            if char.isalpha():
                shift_amount = shift % 26
                if char.islower():
                    result.append(chr((ord(char) - ord('a') + shift_amount) % 26 + ord('a')))
                else:
                    result.append(chr((ord(char) - ord('A') + shift_amount) % 26 + ord('A')))
            else:
                result.append(char)
        return ''.join(result)

    def vigenere_cipher(self, plaintext):
        key_as_int = [ord(char) for char in self.key]
        plaintext_int = [ord(char) for char in plaintext]
        ciphertext = []
        key_index = 0
        for i, val in enumerate(plaintext_int):
            if val.isalpha():
                shift = key_as_int[key_index % len(self.key)] - ord('a')
                ciphertext.append(chr((val - ord('a') + shift) % 26 + ord('a')))
                key_index += 1
            else:
                ciphertext.append(val)
        return ''.join(ciphertext)

    def rail_fence_cipher(self, plain_text, rails):
        result = [''] * rails
        row = 0
        direction = 1
        for char in plain_text:
            result[row] += char
            row += direction
            if row == rails - 1 or row == 0:
                direction = -direction
        return ''.join(result)