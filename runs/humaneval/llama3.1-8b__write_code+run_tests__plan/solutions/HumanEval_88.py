import copy

def sort_array(array):
    if not array:
        return []
    first_last_sum = array[0] + array[-1]
    if first_last_sum % 2 == 0:
        return copy.deepcopy(sorted(array, reverse=True))
    else:
        return copy.deepcopy(sorted(array))