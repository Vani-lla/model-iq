def reverse_delete(s,c):
    return ''.join([x for x in s if x not in c])[::-1] == ''.join([x for x in s if x not in c])