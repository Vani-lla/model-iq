import string

def count_unique(word):
    return len(set(word))

def find_max(words):
    max_word = max(words, key=lambda word: (count_unique(word), word))
    return max_word
