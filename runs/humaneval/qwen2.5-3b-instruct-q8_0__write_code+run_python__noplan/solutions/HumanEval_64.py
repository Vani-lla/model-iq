def vowels_count(s):
    count = 0
    if s.endswith('y') or s.endswith('Y'):
        count += 1
    for char in s:
        if char in 'aeiouAEIOU':
            count += 1
    return count
