def pluck(arr):
    even_nodes = [i for i, x in enumerate(arr) if x % 2 == 0]
    if not even_nodes:
        return []
    return [min(even_nodes), min(even_nodes)]