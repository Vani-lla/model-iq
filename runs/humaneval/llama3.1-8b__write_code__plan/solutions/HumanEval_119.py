import collections

def match_parens(lst):
    s1, s2 = lst
    count1 = collections.Counter(s1)[')'] - collections.Counter(s1)['(']
    count2 = collections.Counter(s2)[')'] - collections.Counter(s2)['(']
    total_count = count1 + count2
    if total_count == 0 or (count1 == 0 and count2 == 0):
        return 'Yes'
    elif (count1 < 0 and count2 > 0) or (count1 > 0 and count2 < 0):
        return 'Yes'
    else:
        return 'No'
