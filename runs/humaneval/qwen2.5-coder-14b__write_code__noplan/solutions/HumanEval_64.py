def vowels_count(s):
    vowels = set('aeiouAEIOU')
    count = sum(1 for char in s if char in vowels)
    if s.endswith('y') or s.endswith('Y'):
        count += 1
    return count

# Test cases
print(vowels_count("abcde"))  # Output: 2
print(vowels_count("ACEDY"))  # Output: 3
print(vowels_count("rhythm")) # Output: 0
print(vowels_count("sky"))    # Output: 1
print(vowels_count("quickly"))# Output: 2
print(vowels_count(""))       # Output: 0
print(vowels_count("bcdfg"))  # Output: 0
print(vowels_count("AEIOUY")) # Output: 6
