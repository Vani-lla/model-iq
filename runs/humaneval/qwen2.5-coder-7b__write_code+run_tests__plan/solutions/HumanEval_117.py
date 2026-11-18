def is_consonant(char):
    return char.isalpha() and char.lower() not in 'aeiou'

def select_words(s, n):
    words = s.split()
    selected_words = []
    for word in words:
        consonant_count = sum(1 for char in word if is_consonant(char))
        if consonant_count == n:
            selected_words.append(word)
    return selected_words