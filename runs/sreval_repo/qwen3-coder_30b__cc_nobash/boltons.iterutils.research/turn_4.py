def research(root, query=lambda p, k, v: True, reraise=False):
    ret = []

    if not callable(query):
        raise TypeError('query expected callable, not: %r' % query)

    # Only process direct key-value pairs, no nested traversal
    if hasattr(root, 'items'):
        for key, value in root.items():
            try:
                if query((), key, value):
                    ret.append(value)  # Only return value, not path
            except Exception:
                if reraise:
                    raise

    return ret
