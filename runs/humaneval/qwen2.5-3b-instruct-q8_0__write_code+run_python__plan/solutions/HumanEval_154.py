def cycpattern_check(a , b):
    def is_rotation(s, goal):
        return s + s.find(goal) + len(goal) == s or s.find(goal) != -1
    return is_rotation(a, b) or any(is_rotation(a, b[i:] + b[:i]) for i in range(len(b)))