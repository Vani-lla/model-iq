from typing import List
def filter_by_substring(strings: List[str], substring: str) -> List[str]:
    filtered = []
    for string in strings:
        if substring in string:
            filtered.append(string)
    return filtered