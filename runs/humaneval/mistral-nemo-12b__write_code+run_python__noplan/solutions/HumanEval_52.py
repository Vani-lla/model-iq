def below_threshold(l: list, t: int) -> bool:
    return all(num < t for num in l)

