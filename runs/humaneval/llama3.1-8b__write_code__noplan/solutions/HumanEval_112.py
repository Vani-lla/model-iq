def reverse_delete(s,c):
    return (''.join([i for i in s if i not in c]), s == s[::-1])