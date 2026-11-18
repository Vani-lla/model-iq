def generate_rotations(word):
    rotations = []
    n = len(word)
    for i in range(n):
        rotations.append(word[i:] + word[:i])
    return rotations

def cycpattern_check(a, b):
    rotations = generate_rotations(b)
    for rotation in rotations:
        if rotation in a:
            return True
    return False

# Test cases
print(cycpattern_check("abcd", "abd"))  # False
print(cycpattern_check("hello", "ell"))  # True
print(cycpattern_check("whassup", "psus"))  # False
print(cycpattern_check("abab", "baa"))  # True
print(cycpattern_check("efef", "eeff"))  # False
print(cycpattern_check("himenss", "simen"))  # True