def check_if_last_char_is_a_letter(txt):
    # Trim the string to remove trailing spaces
    txt = txt.rstrip()

    # Check if the string is empty after trimming
    if not txt:
        return False

    # Get the last character of the string
    last_char = txt[-1]

    # Check if the last character is an alphabetical character
    if not last_char.isalpha():
        return False

    # Check if the last character is not part of a word
    if len(txt) == 1 or txt[-2] == ' ':
        return True

    return False