def vowels_count(s):
    count = 0
    for char in s:
        if char.lower() in 'aeiouy' and (char.lower() != 'y' or s.endswith(char)):
            count += 1
    return count

# FIX = """
# Add more test cases.
"""

# Example:
# >>> vowels_count("abcde")
# 2
# >>> vowels_count("ACEDY")
# 3
