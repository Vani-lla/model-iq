import string

def count_unique(word):
    return len(set(word))

def find_max(words):
    max_unique = 0
    max_word = ''
    for word in words:
        unique = count_unique(word)
        if unique > max_unique:
            max_unique = unique
            max_word = word
        elif unique == max_unique and word < max_word:
            max_word = word
    return max_word

write_code(