def select_words(s, n):
    consonants = set('bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ')
    words = s.split()
    result = [word for word in words if sum(1 for char in word if char in consonants) == n]
    return result