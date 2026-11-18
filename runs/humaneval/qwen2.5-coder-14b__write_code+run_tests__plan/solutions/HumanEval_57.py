def monotonic(l: list):
    if len(l) <= 1:
        return True
    
    direction = None
    for i in range(1, len(l)):
        if l[i] != l[i - 1]:
            direction = 'increasing' if l[i] > l[i - 1] else 'decreasing'
            break
    
    if direction is None:
        return True
    
    for i in range(1, len(l)):
        if (direction == 'increasing' and l[i] < l[i - 1]) or (direction == 'decreasing' and l[i] > l[i - 1]):
            return False
    
    return True