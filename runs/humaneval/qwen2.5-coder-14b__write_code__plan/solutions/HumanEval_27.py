def flip_case(string: str) -> str:
    flipped_string = []
    for char in string:
        if char.islower():
            flipped_string.append(char.upper())
        else:
            flipped_string.append(char.lower())
    return ''.join(flipped_string)