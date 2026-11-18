def histogram(test):
    if not test:
        return {}
    letters = test.split()
    count = {}
    for letter in letters:
        if letter in count:
            count[letter] += 1
        else:
            count[letter] = 1
    max_count = max(count.values())
    result = {letter: cnt for letter, cnt in count.items() if cnt == max_count}
    return result