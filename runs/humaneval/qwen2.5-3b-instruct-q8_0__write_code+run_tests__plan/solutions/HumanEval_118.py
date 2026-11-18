def get_closest_vowel(word):
    closest_vowel = ''
    for i in range(len(word)-1, 0, -1):
        if word[i].lower() in 'aeiou' and (i == len(word)-1 or word[i+1].lower() not in 'aeiou'):
            closest_vowel = word[i]
            break
    return closest_vowel if closest_vowel else ''