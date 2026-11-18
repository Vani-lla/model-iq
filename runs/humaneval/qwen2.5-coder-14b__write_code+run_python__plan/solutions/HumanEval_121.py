def solution(lst):
    total_sum = 0
    for index, value in enumerate(lst):
        if index % 2 == 0 and value % 2 != 0:
            total_sum += value
    return total_sum