def anti_shuffle(s):
    import re
    words = re.findall(r'\b\w+\b', s)
    sorted_words = [''.join(sorted(word)) for word in words]
    punctuation = re.findall(r'[\W_]+', s)
    result = ''
    word_index = 0
    for char in s:
        if char.isalpha():
            result += sorted_words[word_index]
            word_index += 1
        else:
            result += char
    return result
