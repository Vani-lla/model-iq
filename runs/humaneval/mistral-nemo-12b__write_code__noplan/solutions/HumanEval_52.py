def below_threshold(l: list, t: int) -> bool:
    return all(x < t for x in l)

# Test cases

def test_below_threshold():
    assert below_threshold([1, 2, 4, 10], 100)
    assert not below_threshold([1, 20, 4, 10], 5)

test_below_threshold()