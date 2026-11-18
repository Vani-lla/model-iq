def split_words(txt):
    words = txt.split()
    if not words:
        words = txt.split(',')
        if not words:
            return sum(1 for i, c in enumerate(txt.lower()) if 'a' <= c <= 'z' and i % 2 == 1)
    return words