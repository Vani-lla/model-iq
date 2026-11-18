def correct_bracketing(brackets: str):
    opening_count = brackets.count('(')
    closing_count = brackets.count(')')
    return opening_count == closing_count

# Test cases
print(correct_bracketing("()"))
print(correct_bracketing("(\)"))
print(correct_bracketing("(\)()"))
print(correct_bracketing("(\)()\)"))