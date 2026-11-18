def any_int(x, y, z):
    if not all(map(lambda n: isinstance(n, int), [x, y, z])):
        return False
    if x == y + z or y == x + z or z == x + y:
        return True
    return False
