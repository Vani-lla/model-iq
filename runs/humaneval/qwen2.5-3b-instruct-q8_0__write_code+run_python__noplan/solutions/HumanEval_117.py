def select_words(s, n):
    if not s:
        return []
    vowels = 'aeiouAEIOU'
    words = s.split()
    result = []
    for word in words:
        count = 0
        for char in word:
            if char not in vowels:
                count += 1
        if count == n:
            result.append(word)
    return result