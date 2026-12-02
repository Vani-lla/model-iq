def _fix_clear_tags(x):
    _fix = _fix_clear_tags

    if isinstance(x, list):
        return x

    elif isinstance(x, dict):
        d = dict((k, v) for k, v in x.items())

        # handle cleared keys
        for k, v in list(d.items()):
            if isinstance(k, ClearedValue):
                del d[k]
                d[_strip_clear_tag(k)] = ClearedValue(_strip_clear_tag(v))

        return d

    elif isinstance(x, ClearedValue):
        return ClearedValue(_fix(x.value))

    else:
        return x
