def find_max(words):
    max_unique = ''
    max_unique_count = 0
    for word in words:
        unique_count = len(set(word))
        if unique_count > max_unique_count:
            max_unique = word
            max_unique_count = unique_count
        elif unique_count == max_unique_count:
            if word < max_unique:
                max_unique = word
    return max_unique