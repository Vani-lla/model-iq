import string

def get_closest_vowel(word):
    # Define vowels
    vowels = set(string.ascii_letters)

    # Reverse the word
    reversed_word = word[::-1]

    # Iterate through the word
    for i in range(len(reversed_word) - 2):
        # Check if the current character is a vowel
        if reversed_word[i] in vowels:
            # Check for consonants on both sides
            if reversed_word[i - 1] not in vowels and reversed_word[i + 1] not in vowels:
                # Return the closest vowel
                return reversed_word[i]

    # Return an empty string if no vowel is found
    return ""