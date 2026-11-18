def histogram(test):
    result = {}
    max_count = 0
    for char in test:
        if char == ' ':
            continue
        if char in result:
            result[char] += 1
        else:
            result[char] = 1
    for char, count in result.items():
        if count == max(result.values()):
            if len(result) == 1 or char not in result[list(result.keys())[0]]:
                result = {char: count}
    return result
