def split_words(txt):
    words = txt.split()
    if len(words) == 1:
        words = txt.split(',')
        if len(words) == 1:
            return sum(1 for i in range(ord('a'), ord('z')+1) if (i - ord('a')) % 2 == 0)
        else:
            return words
    else:
        return words