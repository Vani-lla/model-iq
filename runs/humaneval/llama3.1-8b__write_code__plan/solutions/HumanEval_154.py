import string

def cycpattern_check(a, b):
    # Check if the second word is a substring of the first word
    if b in a:
        return True

    # Generate all rotations of the second word
    rotations = [b[i:] + b[:i] for i in range(len(b))]

    # Check if any rotation of the second word is a substring of the first word
    for rotation in rotations:
        if rotation in a:
            return True

    # If no rotation is a substring, return False
    return False