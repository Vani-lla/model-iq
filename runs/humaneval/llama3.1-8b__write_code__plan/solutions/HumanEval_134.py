import re

def check_if_last_char_is_a_letter(txt):
    words = txt.split()
    last_char = words[-1][-1]
    return re.match("^[a-zA-Z]$", last_char) is not None and len(words) == 1
