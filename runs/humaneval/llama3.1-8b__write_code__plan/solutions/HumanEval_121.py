import math

def is_odd(n):
    return n % 2 != 0

def is_even_position(i, lst):
    return i % 2 == 0

def solution(lst):
    return sum([num for i, num in enumerate(lst) if is_odd(num) and is_even_position(i, lst)])