def cycpattern_check(a, b):
    def rotations(word):
        return [word[i:] + word[:i] for i in range(len(word))]

    for rotation in rotations(b):
        if rotation in a:
            return True
    return False
