def anti_shuffle(s):
    return ' '.join(''.join(sorted(c) for c in word) for word in s.split())