def solve(s):
    letters = [char for char in s if char.isalpha()]
    if not letters:
        return s[::-1]
    else:
        case_reversed = [char.swapcase() if char.isalpha() else char for char in s]
        return ''.join(case_reversed)