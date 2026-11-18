def sum_consonants(word):
    return sum(1 for char in word if char not in 'aeiouAEIOU')

def select_words(s, n):
    if not s:
        return []
    words = s.split()
    result = []
    for word in words:
        if sum_consonants(word) == n:
            result.append(word)
    return result