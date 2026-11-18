def histogram(test):
    if not test:
        return {}
    letter_counts = {}
    for char in test:
        if char == ' ':
            continue
        if char in letter_counts:
            letter_counts[char] += 1
        else:
            letter_counts[char] = 1
    max_count = max(letter_counts.values())
    result = {char: count for char, count in letter_counts.items() if count == max_count}
    return result