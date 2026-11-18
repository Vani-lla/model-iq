def select_words(s, n):
    vowels = 'aeiou'
    words = s.split()
    result = []
    for word in words:
        consonants = sum(1 for char in word if char.isalpha() and char.lower() not in vowels)
        if consonants == n:
            result.append(word)
    return result