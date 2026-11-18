import itertools

def same_chars(s0: str, s1: str):
    # Sort the characters in each string
    s0_sorted = ''.join(sorted(s0))
    s1_sorted = ''.join(sorted(s1))

    # Compare the sorted strings
    return s0_sorted == s1_sorted

# Test cases
print(same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc'))
print(same_chars('abcd', 'dddddddabc'))
print(same_chars('dddddddabc', 'abcd'))
print(same_chars('eabcd', 'dddddddabc'))
print(same_chars('abcd', 'dddddddabce'))
print(same_chars('eabcdzzzz', 'dddzzzzzzzddddabc'))