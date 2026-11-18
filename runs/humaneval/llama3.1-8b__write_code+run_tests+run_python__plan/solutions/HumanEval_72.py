def will_it_fly(q, w):
    def is_balanced(lst):
        return lst == lst[::-1]

    def sum_elements(lst):
        return sum(lst)

    return is_balanced(q) and sum_elements(q) <= w