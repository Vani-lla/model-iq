from collections import Counter
def same_chars(s0: str, s1: str) -> bool:
    # Normalize the strings by converting them to lowercase
    s0 = s0.lower()
    s1 = s1.lower()
    
    # Count the frequency of each character in both strings
    counter_s0 = Counter(s0)
    counter_s1 = Counter(s1)
    
    # Compare the frequency dictionaries
    return counter_s0 == counter_s1