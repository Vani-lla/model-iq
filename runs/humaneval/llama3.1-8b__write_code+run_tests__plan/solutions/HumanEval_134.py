def check_if_last_char_is_a_letter(txt):
    words = txt.split()
    last_char = words[-1][-1]
    if len(words) == 1 and len(txt) > 1 and last_char.isalpha():
        return True
    return False