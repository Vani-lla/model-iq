def to_text(self, full_quote=False):
    """Return a string representation of the URL by combining its components
    (scheme, authority, path, query, and fragment).

    Args:
       full_quote (bool): Whether or not to apply IDNA encoding to the
          host portion of the URL. Defaults to ``False``.

    >>> url = URL('http://example.com:8042/path?query=value#fragment')
    >>> print(url.to_text())
    http://example.com:8042/path?query=value#fragment
    """
    parts = []
    _add = parts.append

    if self.scheme:
        _add(self.scheme)
        _add(':')

    if self.uses_netloc:
        _add('//')
        _add(self.get_authority(full_quote=full_quote, with_userinfo=True))

    _add(self.path)

    if self._query:
        _add('?')
        _add(self._query)

    if self.fragment:
        _add('#')
        _add(self.fragment)

    return u''.join(parts)
