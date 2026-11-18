import operator

def sort_array(arr):
    def count_ones(n):
        return bin(n).count('1')

    return sorted(arr, key=operator.itemgetter(count_ones, lambda x: x))