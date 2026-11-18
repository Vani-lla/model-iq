def fix_spaces(text):
    words_and_spaces = list(text)
    result = []
    consecutive_spaces = 0

    for element in words_and_spaces:
        if element == ' ':
            consecutive_spaces += 1
        else:
            if consecutive_spaces > 2:
                result.append('-')
            elif consecutive_spaces > 0:
                result.extend(['_'] * consecutive_spaces)
            result.append(element)
            consecutive_spaces = 0

    if consecutive_spaces > 2:
        result.append('-')
    elif consecutive_spaces > 0:
        result.extend(['_'] * consecutive_spaces)

    return ''.join(result)