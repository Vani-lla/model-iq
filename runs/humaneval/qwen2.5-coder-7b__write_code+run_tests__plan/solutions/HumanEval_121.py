def solution(lst):
    sum_odd = 0
    for i in range(0, len(lst), 2):
        if lst[i] % 2 != 0:
            sum_odd += lst[i]
    return sum_odd
