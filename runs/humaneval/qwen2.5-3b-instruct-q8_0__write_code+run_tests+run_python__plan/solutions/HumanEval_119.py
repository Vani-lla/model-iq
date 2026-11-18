def match_parens(lst):
    total_parentheses = sum(lst)
    if total_parentheses % 2 != 0:
        return 'No'
    if lst[0] == ')' or lst[1] == '(':
        return 'No'
    for i in range(2):
        if lst[i] == '(':
            return 'Yes'
    return 'No'