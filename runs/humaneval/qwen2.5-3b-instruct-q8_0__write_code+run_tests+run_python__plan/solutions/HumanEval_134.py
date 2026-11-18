def check_if_last_char_is_a_letter(txt):
    if not txt:
        return False
    last_char = txt[-1]
    if last_char.isalpha() and not (last_char.islower() and ' ' in txt[:-1] or last_char.isupper() and ' ' in txt[:-1]):
        return True
    return False