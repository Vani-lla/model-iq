def string_sequence(n: int) -> str:
    if n == 0:
        return '0'
    else:
        return ' '.join(map(str, range(n + 1)))