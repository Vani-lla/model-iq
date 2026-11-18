def get_closest_vowel(word):
    closest_vowel = ''
    vowels = 'aeiouAEIOU'
    for i in range(len(word)-1, 0, -1):
        if word[i] in vowels and (i+1 < len(word) and word[i+1] not in vowels):
            closest_vowel = word[i]
            break
    return closest_vowel