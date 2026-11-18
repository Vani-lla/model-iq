def correct_bracketing(brackets: str):
    return brackets.count('(') == brackets.count(')')

# Test cases
print(correct_bracketing("()"))  # True
print(correct_bracketing("("))  # False
print(correct_bracketing("()()"))  # True
print(correct_bracketing(")(("))  # False