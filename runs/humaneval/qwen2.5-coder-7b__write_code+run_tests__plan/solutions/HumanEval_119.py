def match_parens(lst):
    def is_balanced(s):
        balance = 0
        for char in s:
            if char == '(':
                balance += 1
            else:
                balance -= 1
            if balance < 0:
                return False
        return balance == 0

    for s in [lst[0] + lst[1], lst[1] + lst[0]]:
        if is_balanced(s):
            return 'Yes'
    return 'No'
