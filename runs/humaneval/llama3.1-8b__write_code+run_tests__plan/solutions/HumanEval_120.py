import heapq

def maximum(arr, k):
    # Sort the array in ascending order
    arr.sort()
    # Select the maximum k numbers
    return heapq.nlargest(k, arr)
