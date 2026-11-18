def monotonic(l: list):
    if len(l) <= 1:
        return True
    
    i = 1
    while i < len(l) and l[i] == l[i - 1]:
        i += 1
    
    if i == len(l):
        return True
    
    increasing = l[i] > l[i - 1]
    
    for j in range(i + 1, len(l)):
        if (increasing and l[j] < l[j - 1]) or (not increasing and l[j] > l[j - 1]):
            return False
    
    return True