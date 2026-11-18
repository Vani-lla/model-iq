import re
def fix_spaces(text):
    text = text.replace(' ', '_')
    text = re.sub(r'_+', '-', text)
    return text