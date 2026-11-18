from typing import List

def all_prefixes(string: str) -> List[str]:
    prefixes = [string[i:] for i in range(len(string))]
    return sorted(prefixes)
