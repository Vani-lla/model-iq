def select_words(s, n):
    def count_consonants(word):
        vowels = 'aeiou'
        count = 0
        for char in word:
            if char.isalpha() and char.lower() not in vowels:
                count += 1
        return count

    words = s.split()
    result = []
    for word in words:
        if count_consonants(word) == n:
            result.append(word)
    return result