from typing import List, Any

def filter_integers(values: List[Any]) -> List[int]:
    filtered_integers = []
    for value in values:
        if isinstance(value, int):
            filtered_integers.append(value)
    return filtered_integers
