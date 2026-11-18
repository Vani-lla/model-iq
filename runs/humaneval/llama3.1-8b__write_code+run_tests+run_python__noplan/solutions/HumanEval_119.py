def match_parens(lst):
    if lst[0].count('(') == lst[0].count(')') and lst[1].count('(') == lst[1].count(')'):
        return 'Yes'
    elif lst[0].count('(') == lst[0].count(')') or lst[1].count('(') == lst[1].count(')'):
        return 'Yes'
    else:
        return 'No'
