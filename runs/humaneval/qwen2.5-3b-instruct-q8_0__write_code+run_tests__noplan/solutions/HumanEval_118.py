def get_closest_vowel(word):
    vowels = 'aeiouAEIOU'
    result = ''
    for i in range(len(word)-2):
        if word[i] not in vowels and word[i+1] in vowels and word[i+2] not in vowels:
            result = word[i+1]
    return result