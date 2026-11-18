def fix_spaces(text):
    result = []
    space_count = 0
    for char in text:
        if char == ' ':
            space_count += 1
            if space_count > 2:
                result.append('-')
            else:
                result.append('_')
        else:
            result.append(char)
    return ''.join(result)