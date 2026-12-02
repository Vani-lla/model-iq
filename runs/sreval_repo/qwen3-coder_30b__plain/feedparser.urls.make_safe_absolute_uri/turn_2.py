def make_safe_absolute_uri(base, rel=None):
    if not base:
        return rel or ''
    if not rel:
        return base or ''
    return _urljoin(base, rel)
