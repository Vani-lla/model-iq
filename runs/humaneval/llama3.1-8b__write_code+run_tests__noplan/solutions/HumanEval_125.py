def split_words(txt):
    words = txt.split()
    if ',' in txt and not words:
        return txt.count(',')
    elif not ',' in txt and not words:
        return sum(1 for i in range(ord('a'), ord('z')+1) if i % 2 != 0)
    else:
        return words