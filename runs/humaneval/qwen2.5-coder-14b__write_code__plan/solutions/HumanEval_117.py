def select_words(s, n):
    if not s:
        return []
    
    def count_consonants(word):
        consonants = "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"
        return sum(1 for char in word if char in consonants)
    
    words = s.split()
    result = [word for word in words if count_consonants(word) == n]
    
    return result