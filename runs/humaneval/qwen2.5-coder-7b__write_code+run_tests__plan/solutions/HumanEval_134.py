def check_if_last_char_is_a_letter(txt):
    if not txt:
        return False
    txt = txt.rstrip()
    if not txt or not txt[-1].isalpha():
        return False
    if len(txt) == 1 or txt[-2] == ' ':
        return True
    return False