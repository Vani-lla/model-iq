class DecryptionUtils:
    def __init__(self, key):
        self.key = key

    def caesar_decipher(self, ciphertext, shift):
        plaintext = []
        for i, char in enumerate(ciphertext):
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                new_char = chr(base + (ord(char) - base - shift) % 26)
                plaintext.append(new_char)
            else:
                plaintext.append(char)
        return ''.join(plaintext)

    def vigenere_decipher(self, ciphertext):
        key_len = len(self.key)
        key_index = 0
        plaintext = []
        for char in ciphertext:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                key_char = self.key[key_index % key_len]
                shift = ord(key_char) - ord('A')
                new_char = chr(base + (ord(char) - base - shift) % 26)
                plaintext.append(new_char)
                key_index += 1
            else:
                plaintext.append(char)
        return ''.join(plaintext)

    def rail_fence_decipher(self, encrypted_text, rails):
        rail_text = [''] * rails
        rail_index = 0
        direction = 1
        for char in encrypted_text:
            rail_text[rail_index] += char
            rail_index += direction
            if rail_index == 0 or rail_index == rails - 1:
                direction *= -1
        return ''.join(rail_text)