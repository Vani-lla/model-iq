def max_element(l: list): 
    if not isinstance(l, list):
        raise TypeError('Input must be a list')
    if len(l) == 0:
        raise ValueError('List is empty')
    return max(l)