def match_parens(lst):
    
    def check_parens(s):
        count = 0
        for c in s:
            if c == '(': 
                count += 1
            elif c == ')':
                count -= 1
            if count < 0:
                return False
        return count == 0
    
    str1, str2 = lst
    
    if check_parens(str1) and check_parens(str2):
        return 'Yes'
    elif check_parens(str1 + str2) or check_parens(str2 + str1):
        return 'Yes'
    else:
        return 'No'
