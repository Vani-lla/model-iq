def fix_spaces(text):
    # Split the text into words and spaces
    parts = text.split()
    result = []

    # Iterate through the parts
    for part in parts:
        if part == ' ':
            # Count consecutive spaces
            consecutive_spaces = 1
            while len(parts) > 1 and parts[1] == ' ':
                consecutive_spaces += 1
                parts.pop(0)

            if consecutive_spaces > 2:
                result.append('-')
            else:
                result.extend(['_'] * consecutive_spaces)
        else:
            result.append(part)

    return ''.join(result)