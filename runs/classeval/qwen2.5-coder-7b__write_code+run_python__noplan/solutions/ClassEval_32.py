class DecryptionUtils:
    def __init__(self, key):
        self.key = key

    def caesar_decipher(self, ciphertext, shift):
        plaintext = ''
        for char in ciphertext:
            if char.isalpha():
                shift_amount = shift % 26
                if char.islower():
                    plaintext += chr((ord(char) - ord('a') - shift_amount) % 26 + ord('a'))
                else:
                    plaintext += chr((ord(char) - ord('A') - shift_amount) % 26 + ord('A'))
            else:
                plaintext += char
        return plaintext

    def vigenere_decipher(self, ciphertext):
        key = self.key
        key_length = len(key)
        key_as_int = [ord(i) for i in key]
        ciphertext_int = [ord(i) for i in ciphertext]
        plaintext_int = [c - k for c, k in zip(ciphertext_int, key_as_int)]
        plaintext_int = [i % 26 for i in plaintext_int]
        plaintext = ''.join([chr(i + 65) if i >= 26 else chr(i + 97) for i in plaintext_int])
        return plaintext

    def rail_fence_decipher(self, encrypted_text, rails):
        rail = ['' for i in range(rails)]
        rail_index = 0
        direction = 1
        for i in range(len(encrypted_text)):
            rail[rail_index] += encrypted_text[i]
            if rail_index == 0:
                direction = 1
            elif rail_index == rails - 1:
                direction = -1
            rail_index += direction
        plaintext = ''
        rail_index = 0
        for i in range(rails):
            for j in range(len(rail[i])):
                plaintext += rail[i][j]
        return plaintext
