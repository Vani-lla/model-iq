def match_parens(lst):
    
    def check_parens(s):
        count = 0
        for p in s:
            if p == '(': 
                count += 1
            elif p == ')':
                count -= 1
            if count < 0:
                return False
        return count == 0
    
    s1, s2 = lst
    return 'Yes' if check_parens(s1 + s2) or check_parens(s2 + s1) else 'No'
