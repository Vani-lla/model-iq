import copy

def sort_array(array):
    if not array:
        return []
    first = array[0]
    last = array[-1]
    sum_first_last = first + last
    if sum_first_last % 2 == 0:
        return copy.deepcopy(sorted(array, reverse=True))
    else:
        return copy.deepcopy(sorted(array))