def is_even(n):
    return n % 2 == 0

def get_index(lst, elem):
    return lst.index(elem)

def add(lst):
    return sum([elem for i, elem in enumerate(lst) if is_even(elem) and get_index(lst, elem) % 2 != 0])