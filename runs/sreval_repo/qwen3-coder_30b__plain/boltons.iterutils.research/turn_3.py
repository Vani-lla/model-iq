# Include only values that are integers
research(data, query=lambda p, k, v: isinstance(v, int))

# Include only values with keys that start with 'a'
research(data, query=lambda p, k, v: str(k).startswith('a'))
