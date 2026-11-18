def match_parens(lst):
    
    def is_good(s):
        count = 0
        for c in s:
            if c == '(': count += 1
            elif c == ')': count -= 1
            if count < 0: return False
        return count == 0
    
    a, b = lst
    return 'Yes' if is_good(a + b) or is_good(b + a) else 'No'

