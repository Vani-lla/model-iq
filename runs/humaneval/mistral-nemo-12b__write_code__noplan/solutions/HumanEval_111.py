def histogram(test):
    counts = {}
    for letter in test.split(): 
        if letter in counts:
            counts[letter] += 1
        else:
            counts[letter] = 1
    max_count = max(counts.values())
    result = {k: v for k, v in counts.items() if v == max_count}
    return result