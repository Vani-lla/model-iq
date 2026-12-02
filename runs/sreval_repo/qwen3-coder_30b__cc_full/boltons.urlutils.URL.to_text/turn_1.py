def to_text(self, full_quote=False):
    """Return a string representation of the URL by combining its components.

    Args:
        full_quote (bool): Whether or not to percent-quote special characters.
    """
    parts = []
    _add = parts.append

    # Add scheme if present
    if self.scheme:
        _add(self.scheme)
        _add(':')

    # Add authority (netloc) if the scheme uses it
    authority = self.get_authority(full_quote=full_quote, with_userinfo=True)
    if authority:
        _add('//')
        _add(authority)

    # Add path
    if self.path:
        _add(self.path)
    elif not authority and self.scheme:
        # If there's no authority but there is a scheme, we still need a path
        _add('/')

    # Add query string
    if self._query:
        _add('?')
        _add(self._query)

    # Add fragment
    if self.fragment:
        _add('#')
        _add(self.fragment)

    return u''.join(parts)
