def vowels_count(s):
    vowels = "aeiou"
    count = 0
    s = s.lower()
    
    for i, char in enumerate(s):
        if char in vowels:
            count += 1
        elif char == 'y' and i == len(s) - 1:
            count += 1
    
    return count