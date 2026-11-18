def check_if_last_char_is_a_letter(txt):
    if not txt or txt[-1].isspace():
        return False
    if txt[-1].isalpha():
        if len(txt) == 1 or txt[-2].isspace():
            return True
    return False