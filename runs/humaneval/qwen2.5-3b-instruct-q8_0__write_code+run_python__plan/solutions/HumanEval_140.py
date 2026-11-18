def fix_spaces(text):
    result = []
    i = 0
    while i < len(text):
        if text[i] == ' ':
            if i == 0 or text[i-1] == ' ':
                result.append('_')
            else:
                result.append(' ')  # Preserve existing spaces
        else:
            result.append(text[i])
        i += 1
    return ''.join(result)