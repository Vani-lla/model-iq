def circular_shift(x, shift):
    if shift > 0:
        return str(x)[-shift:] + str(x)[:-shift]
    else:
        return str(x)

# Test cases

def test_circular_shift():
    assert circular_shift(12, 1) == '21'
    assert circular_shift(12, 2) == '12'
    assert circular_shift(12, 0) == '12'
    assert circular_shift(12, 3) == '21'

test_circular_shift()