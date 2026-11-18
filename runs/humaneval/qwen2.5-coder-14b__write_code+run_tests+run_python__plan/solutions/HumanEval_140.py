import re
def fix_spaces(text):
    # Replace more than 2 consecutive spaces with a single hyphen
    text = re.sub(r' {3,}', '-', text)
    # Replace all remaining single spaces with underscores
    text = text.replace(' ', '_')
    return text