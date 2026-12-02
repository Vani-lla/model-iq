def dict_subset(d, keys):
    """Return a new dictionary containing only the specified keys and their values from d."""
    return {key: d[key] for key in keys if key in d}
