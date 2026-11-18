from typing import List

def filter_by_substring(strings: List[str], substring: str) -> List[str]:
    return [s for s in strings if substring in s]

filter_by_substring([], 'a')
filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a')