def solution(lst):
    sum_odd_even = 0
    for i in range(len(lst)):
        if i % 2 == 0:
            if lst[i] % 2 != 0:
                sum_odd_even += lst[i]
    return sum_odd_even