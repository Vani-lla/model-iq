def vowels_count(s):
    vowels = set('aeiouAEIOU')
    count = sum(1 for char in s if char in vowels)
    if s.endswith('y') or s.endswith('Y'):
        count += 1
    return count

# Test cases
assert vowels_count("abcde") == 2
assert vowels_count("ACEDY") == 3
assert vowels_count("rhythm") == 1
assert vowels_count("SYZYGY") == 1
assert vowels_count("quick") == 1
assert vowels_count("fly") == 0
assert vowels_count("") == 0
assert vowels_count("AEIOUY") == 6
assert vowels_count("bcdfg") == 0
assert vowels_count("aEiOuY") == 6