def check_if_last_char_is_a_letter(txt):
    if not txt or not txt[-1].isalpha() or txt[-1].islower():
        return False
    return all(c == ' ' or not c.isalpha() for c in txt[:-1])
