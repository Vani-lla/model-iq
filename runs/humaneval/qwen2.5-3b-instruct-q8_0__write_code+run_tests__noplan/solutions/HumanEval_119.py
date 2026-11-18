def match_parens(lst):
    def is_balanced(s):
        balance = 0
        for char in s:
            if char == '(':
                balance += 1
            elif char == ')':
                balance -= 1
            if balance < 0:
                return False
        return balance == 0
    return is_balanced(lst[0]) or is_balanced(lst[1]) or is_balanced(lst[0] + lst[1]) or is_balanced(lst[1] + lst[0])
