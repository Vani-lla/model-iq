def correct_bracketing(brackets: str):
    return brackets.count('(') == brackets.count(')')

# Test cases
print(correct_bracketing("()"))
print(correct_bracketing("("))
print(correct_bracketing("(()())"))
print(correct_bracketing(")((")))