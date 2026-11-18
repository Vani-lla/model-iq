def check_if_last_char_is_a_letter(txt):
    if not txt.strip():
        return False
    words = txt.strip().split()
    last_word = words[-1]
    return len(last_word) == 1 and last_word.isalpha()