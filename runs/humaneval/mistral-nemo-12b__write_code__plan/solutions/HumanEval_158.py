def count_unique_chars(word):
    return len(set(word))

def find_max(words):
    max_count = 0
    max_word = ""

    for word in words:
        unique_count = count_unique_chars(word)
        if unique_count > max_count:
            max_count = unique_count
            max_word = word
        elif unique_count == max_count and word < max_word:
            max_word = word

    return max_word