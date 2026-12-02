def dict_subset(d, keys):
    """Return a new dictionary containing only the specified keys and their values from d.

    :param dict d: the source dictionary
    :param list keys: list of keys to include in the result
    :rtype: dict
    """
    return {key: d[key] for key in keys if key in d}
