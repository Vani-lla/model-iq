import numpy as np

def is_palindrome(lst):
    return lst == lst[::-1]

def sum_list(lst):
    return sum(lst)

def will_it_fly(q, w):
    return is_palindrome(q) and sum_list(q) <= w
