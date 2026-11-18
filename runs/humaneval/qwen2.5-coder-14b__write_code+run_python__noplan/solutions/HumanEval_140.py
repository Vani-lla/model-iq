def fix_spaces(text):
    import re
    text = text.replace(' ', '_')
    text = re.sub(r'_+', '-', text)
    return text