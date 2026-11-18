def pluck(arr):
    evens = [x for x in arr if x % 2 == 0]
    if evens:
        return min(evens), arr.index(min(evens))
    return []