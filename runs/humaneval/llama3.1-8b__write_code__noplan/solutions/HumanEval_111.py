def histogram(test):
    if not test:
        return {}
    words = test.split()
    max_count = max(words.count(word) for word in set(words))
    return {word: words.count(word) for word in set(words) if words.count(word) == max_count}