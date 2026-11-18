def select_words(s, n):
    if not s:
        return []
    words = s.split()
    result = []
    for word in words:
        if sum(1 for char in word if char.isalpha() and char not in 'aeiouAEIOU') == n:
            result.append(word)
    return result