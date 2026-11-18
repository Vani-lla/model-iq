def check_if_last_char_is_a_letter(txt):
    if not txt:
        return False
    last_char = txt[-1]
    if last_char.isalpha():
        words = txt.split()
        if not words[-1].startswith(last_char):
            return True
    return False