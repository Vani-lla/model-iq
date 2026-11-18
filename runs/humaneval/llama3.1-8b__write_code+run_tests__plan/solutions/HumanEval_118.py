import string

def get_closest_vowel(word):
    # Define the vowels
    vowels = set(string.ascii_lowercase)

    # Reverse the word
    reversed_word = word[::-1]

    # Iterate through the reversed word
    for i in range(len(reversed_word) - 1):
        # Check if the character is a vowel
        if reversed_word[i] in vowels:
            # Check if the character is between two consonants
            if (word[-i-2] not in vowels and word[-i-1] not in vowels) or (word[-i-2] not in vowels and i == len(word) - 1) or (word[-i-1] not in vowels and i == len(word) - 1):
                return reversed_word[i]

    # Return the closest vowel
    return ""
