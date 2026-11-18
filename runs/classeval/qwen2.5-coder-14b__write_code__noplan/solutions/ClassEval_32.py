class DecryptionUtils:
    def __init__(self, key):
        self.key = key

    def caesar_decipher(self, ciphertext, shift):
        return ''.join(chr((ord(char) - shift - 97) % 26 + 97) if char.islower() else char for char in ciphertext)

    def vigenere_decipher(self, ciphertext):
        key_length = len(self.key)
        key_as_int = [ord(i) for i in self.key]
        ciphertext_int = [ord(i) for i in ciphertext]
        plaintext = ''
        for i in range(len(ciphertext_int)):
            value = (ciphertext_int[i] - key_as_int[i % key_length]) % 26
            plaintext += chr(value + 65)
        return plaintext

    def rail_fence_decipher(self, encrypted_text, rails):
        rail_fence = [['' for _ in range(len(encrypted_text))] for _ in range(rails)]
        rail = 0
        direction = 1
        for i in range(len(encrypted_text)):
            rail_fence[rail][i] = '*'
            if rail == 0:
                direction = 1
            elif rail == rails - 1:
                direction = -1
            rail += direction
        index = 0
        for i in range(rails):
            for j in range(len(encrypted_text)):
                if rail_fence[i][j] == '*' and index < len(encrypted_text):
                    rail_fence[i][j] = encrypted_text[index]
                    index += 1
        result = ''
        rail = 0
        direction = 1
        for i in range(len(encrypted_text)):
            result += rail_fence[rail][i]
            if rail == 0:
                direction = 1
            elif rail == rails - 1:
                direction = -1
            rail += direction
        return result