from typing import List
def filter_by_substring(strings: List[str], substring: str) -> List[str]:
    filtered = []
    for s in strings:
        if substring in s:
            filtered.append(s)
    return filtered
