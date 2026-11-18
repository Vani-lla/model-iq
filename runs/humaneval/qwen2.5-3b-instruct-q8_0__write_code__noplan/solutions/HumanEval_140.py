def fix_spaces(text):
    if '  ' in text:
        return fix_spaces(text.replace('  ', '-'))
    return text.replace(' ', '_')