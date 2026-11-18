def pluck(arr):
    even_nodes = [i for i, x in enumerate(arr) if x % 2 == 0]
    if not even_nodes:
        return []
    smallest_value = min(even_nodes)
    return [arr[smallest_value], smallest_value]