import string

def get_closest_vowel(word):
    # Define the vowels
    vowels = set(string.ascii_lowercase)

    # Reverse the word
    reversed_word = word[::-1]

    # Iterate through the reversed word
    for i in range(len(reversed_word) - 1):
        # Check if the current character is a vowel
        if reversed_word[i] in vowels:
            # Check for consonants on both sides
            if (word[-i-2] not in vowels and word[-i-2].isalpha()) and (word[-i-1] not in vowels and word[-i-1].isalpha()):
                # Return the closest vowel
                return reversed_word[i]

    # If no vowel is found, return an empty string
    return ""