import re
def fix_spaces(text):
    # Replace more than two consecutive spaces with a hyphen
    text = re.sub(r' {3,}', '-', text)
    # Replace remaining single spaces with underscores
    text = text.replace(' ', '_')
    return text