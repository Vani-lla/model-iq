import string

def anti_shuffle(s):
    words = s.split()
    sorted_words = [string.ascii_sorted[word] for word in words]
    return ' '.join(sorted_words)

string.ascii_sorted = ''.join(chr(i) for i in range(128))