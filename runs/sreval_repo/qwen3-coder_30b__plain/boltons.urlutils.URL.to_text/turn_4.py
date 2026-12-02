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
    
    # Add scheme if present
    if scheme:
        _add(scheme)
        _add(':')
    
    # Add authority if present
    if authority:
        _add('//')
        _add(authority)
    # Add // if scheme is present and uses_netloc but no authority
    elif scheme and self.uses_netloc:
        _add('//')
    
    # Add path if present
    if path:
        # When both scheme and authority are present, ensure path starts with '/'
        # to comply with URL standards (RFC 3986)
        if authority and not path.startswith('/'):
            _add('/')
        _add(path)
    
    # Add query string if present
    if query_string:
        _add('?')
        _add(query_string)
    
    # Add fragment if present
    if fragment:
        _add('#')
        _add(fragment)
    
    return u''.join(parts)
