def is_sorted(lst):
    if len(lst) <= 1:
        return True
    
    for i in range(len(lst) - 1):
        if lst[i] > lst[i + 1]:
            return False
    
    from collections import Counter
    element_counts = Counter(lst)
    
    for count in element_counts.values():
        if count > 2:
            return False
    
    return True