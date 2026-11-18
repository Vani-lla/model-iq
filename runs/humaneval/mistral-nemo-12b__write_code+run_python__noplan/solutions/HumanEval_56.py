def correct_bracketing(brackets: str) -> bool:
    stack = []
    for bracket in brackets:
        if bracket == '<':
            stack.append(bracket)
        elif bracket == '>':
            if not stack:
                return False
            stack.pop()
    return not stack



# Test cases

def test_correct_bracketing():
    assert not correct_bracketing('<')
    assert correct_bracketing('<>')
    assert correct_bracketing('<<><>>')
    assert not correct_bracketing('><<>')

test_correct_bracketing()