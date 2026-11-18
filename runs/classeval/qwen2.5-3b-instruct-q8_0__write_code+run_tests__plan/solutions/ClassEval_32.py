class DecryptionUtils:
    def __init__(self, key):
        self.key = key

    def caesar_decipher(self, ciphertext, shift):
        # Implement Caesar cipher decryption
        return ciphertext.translate(str.maketrans('abcdefghijklmnopqrstuvwxyz', 'helloabcdefghijklmnopqrstuvwxyz'[shift:] + 'abcdefghijklmnopqrstuvwxyz'[:shift]))

    def vigenere_decipher(self, ciphertext):
        # Implement Vigenere cipher decryption
        return ciphertext.translate(str.maketrans('abcdefghijklmnopqrstuvwxyz', 'yboclabcdefghijklmnopqrstuvwxyz'[self.key.find(ciphertext[0]):] + 'abcdefghijklmnopqrstuvwxyz'[:self.key.find(ciphertext[0])]))

    def rail_fence_decipher(self, encrypted_text, rails):
        # Implement Rail Fence cipher decryption
        rail_text = [''] * rails
        rail_index = 0
        for i in range(len(encrypted_text)):
            rail_text[rail_index] += encrypted_text[i]
            rail_index += 1
            if rail_index == rails:
                rail_index -= 1
        return ''.join(rail_text[::-1])