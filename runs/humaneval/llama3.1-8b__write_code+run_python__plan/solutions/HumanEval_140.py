import re

def fix_spaces(text):
    text = text.replace(" ", "_")
    if re.search(" {3,}", text):
        text = re.sub(" {3,}", "-", text)
    return text