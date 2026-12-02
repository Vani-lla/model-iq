def to_text(self, full_quote=False):
    scheme = self.scheme
    path = u'/'.join([quote_path_part(p, full_quote=full_quote)
                      for p in self.path_parts])
    authority = self.get_authority(full_quote=full_quote,
                                   with_userinfo=True)
    query_string = self.query_params.to_text(full_quote=full_quote)
    fragment = quote_fragment_part(self.fragment, full_quote=full_quote)

    parts = []
    _add = parts.append
    if scheme:
        _add(scheme)
        _add(':')
    if authority:
        _add('//')
        _add(authority)
    elif (scheme and path[:2] != '//' and self.uses_netloc):
        _add('//')
    if path:
        if scheme and authority and path[:1] != '/':
            _add('/')
        _add(path)
    if query_string:
        _add('?')
        _add(query_string)
    if fragment:
        _add('#')
        _add(fragment)
    return u''.join(parts)
