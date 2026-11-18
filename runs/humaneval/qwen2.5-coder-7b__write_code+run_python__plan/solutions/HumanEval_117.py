def is_consonant(char):
    return char.lower() not in 'aeiou' and char.isalpha()

def select_words(s, n):
    words = s.split()
    selected_words = []
    for word in words:
        consonant_count = sum(is_consonant(char) for char in word)
        if consonant_count == n:
            selected_words.append(word)
    return selected_words