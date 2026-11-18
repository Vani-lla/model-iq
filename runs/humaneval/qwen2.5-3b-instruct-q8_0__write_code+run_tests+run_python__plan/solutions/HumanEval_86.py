def anti_shuffle(s):
    result = []
    words = s.split()
    for word in words:
        sorted_word = ''.join(sorted(word))
        result.append(sorted_word)
    return ' '.join(result)