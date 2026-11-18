def add(x: int, y: int) -> int:
    return x + y

def test_add():
    assert add(2, 3) == 5
    assert add(5, 7) == 12

test_add()