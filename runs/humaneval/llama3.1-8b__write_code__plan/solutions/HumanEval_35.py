import typing

def max_element(l: list) -> typing.Union[int, None]:
    if not isinstance(l, list):
        raise TypeError("Input must be a list")
    if len(l) == 0:
        return None
    return max(l)
