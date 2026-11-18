def check_if_last_char_is_a_letter(txt):
    if len(txt) == 0 or not txt[-1].isalpha():
        return False
    if txt[-1] in txt[:-1].split():
        return False
    return True