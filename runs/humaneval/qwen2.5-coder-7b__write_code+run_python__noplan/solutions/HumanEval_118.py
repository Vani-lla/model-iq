import re

def get_closest_vowel(word):
    vowels = 'aeiouAEIOU'
    # Find all consonants in the word
    consonants = re.findall(r'[^aeiouAEIOU]', word)
    # Initialize the closest vowel to an empty string
    closest_vowel = ''
    # Iterate over the consonants from right to left
    for i in range(len(consonants) - 1, 0, -1):
        # Get the current consonant and the previous one
        current_consonant = consonants[i]
        previous_consonant = consonants[i - 1]
        # Get the indices of the current and previous consonants in the word
        current_index = word.index(current_consonant)
        previous_index = word.index(previous_consonant)
        # Get the substring between the current and previous consonants
        substring = word[previous_index + 1:current_index]
        # Find the closest vowel in the substring
        for vowel in vowels:
            if vowel in substring:
                closest_vowel = vowel
                break
        # If a vowel is found, break the loop
        if closest_vowel:
            break
    return closest_vowel
