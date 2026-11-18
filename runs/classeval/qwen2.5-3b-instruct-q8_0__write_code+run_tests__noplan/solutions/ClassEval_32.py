class DecryptionUtils:
    def __init__(self, key):
        self.key = key

    def caesar_decipher(self, ciphertext, shift):
        plaintext = ''
        for char in ciphertext:
            if char.isalpha():
                shift_amount = shift if char.islower() else shift
                plaintext += chr((ord(char) - shift_amount - 97) % 26 + 97 if char.islower() else chr((ord(char) - shift_amount - 65) % 26 + 65)
            else:
                plaintext += char
        return plaintext

    def vigenere_decipher(self, ciphertext):
        plaintext = ''
        key_index = 0
        key = self.key * (len(ciphertext) // len(self.key)) + self.key[:len(ciphertext) % len(self.key)]
        for char in ciphertext:
            if char.isalpha():
                shift_amount = ord(key[key_index]) - 97
                plaintext += chr((ord(char) - shift_amount - 97) % 26 + 97 if char.islower() else chr((ord(char) - shift_amount - 65) % 26 + 65))
                key_index = (key_index + 1) % len(key)
            else:
                plaintext += char
        return plaintext

    def rail_fence_decipher(self, encrypted_text, rails):
        rail_fence = [''] * rails
        rail_index = 0
        for char in encrypted_text:
            rail_fence[rail_index] += char
            rail_index = (rail_index + 1) % rails
        plaintext = ''.join(rail_fence[::-1])
        return plaintext