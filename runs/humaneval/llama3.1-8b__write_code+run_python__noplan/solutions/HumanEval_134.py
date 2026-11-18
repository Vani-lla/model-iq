def check_if_last_char_is_a_letter(txt):
    if len(txt) == 0:
        return False
    last_char = txt[-1]
    if last_char.isalpha() and not txt[:-1].split()[-1].endswith(last_char):
        return True
    return False