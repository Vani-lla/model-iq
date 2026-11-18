from typing import List, Any

def filter_integers(values: List[Any]) -> List[int]:
    filtered_values = []
    for value in values:
        if isinstance(value, int):
            filtered_values.append(value)
    return filtered_values

if __name__ == '__main__':
    import doctest
    doctest.testmod()