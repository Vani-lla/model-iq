def to_text(self, full_quote=False):
    parts = []
    _add = parts.append

    # Add scheme if present
    if self.scheme:
        _add(self.scheme)
        _add(':')

    # Add authority (host:port) if present and scheme uses netloc
    authority = self.get_authority(full_quote=full_quote, with_userinfo=True)
    if authority:
        _add('//')
        _add(authority)

    # Add path if present
    if self.path:
        # When both scheme and authority are present, ensure path begins with slash only if not already absolute
        if self.scheme and authority and self.path[:1] != '/':
            _add('/')
        _add(self.path)

    # Add query string if present
    if self.query_params:
        _add('?')
        _add(self.query_params.to_text())

    # Add fragment if present
    if self.fragment:
        _add('#')
        _add(self.fragment)

    return u''.join(parts)
