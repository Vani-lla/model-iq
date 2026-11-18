import string

def count_consonants(word):
    return sum(1 for char in word if char not in string.ascii_uppercase and char not in string.ascii_lowercase)

def select_words(s, n):
    words = s.split()
    result = []
    for word in words:
        if count_consonants(word) == n:
            result.append(word)
    return result
