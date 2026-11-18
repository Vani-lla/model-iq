import heapq

def maximum(arr, k):
    return heapq.nlargest(k, arr)
