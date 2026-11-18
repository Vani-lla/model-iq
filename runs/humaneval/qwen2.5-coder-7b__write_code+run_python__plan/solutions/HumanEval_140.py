def fix_spaces(text):
    # Split the text into words and spaces
    parts = text.split()
    result = []

    for part in parts:
        if part == ' ':
            result.append('_')
        elif part.count(' ') > 2:
            result.append('-')
        else:
            result.append(part)

    return ''.join(result)