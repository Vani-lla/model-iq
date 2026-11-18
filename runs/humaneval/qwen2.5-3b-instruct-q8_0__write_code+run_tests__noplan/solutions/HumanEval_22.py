def filter_integers(values: List[Any]) -> List[int]:
    return [value for value in values if isinstance(value, int)]

if __name__ == '__main__':
    import doctest
    doctest.testmod()