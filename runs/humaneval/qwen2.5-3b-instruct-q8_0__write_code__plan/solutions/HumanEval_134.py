def check_if_last_char_is_a_letter(txt):
    if not txt:
        return False
    words = txt.split()
    if not words[-1]:
        return False
    last_char = words[-1][-1]
    if last_char.isalpha() and (not words[-2] or not words[-2][-1].isalpha()):
        return True
    return False