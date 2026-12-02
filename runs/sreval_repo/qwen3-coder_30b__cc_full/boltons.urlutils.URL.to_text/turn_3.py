def to_text(self, full_quote=False):
    parts = []
    _add = parts.append

    # Add scheme if present
    if self.scheme:
        _add(self.scheme)
        _add(':')

    # Add authority (netloc) if present and scheme uses netloc
    authority = self.get_authority(full_quote=full_quote, with_userinfo=True)
    if authority:
        _add('//')
        _add(authority)
    elif self.scheme and self.uses_netloc:
        # If scheme uses netloc but no authority, add just the // separator
        _add('//')

    # Add path - always include path, even if empty (but not when it's just a root slash)
    path = u'/'.join([quote_path_part(p, full_quote=full_quote)
                      for p in self.path_parts])
    if path or (not authority and self.scheme):
        # Only add path if there's content or we need to maintain structure
        if not path and not authority:
            # Special case: scheme with no authority and no path - need a root slash
            _add('/')
        else:
            _add(path)

    # Add query string if present
    query_string = self.query_params.to_text(full_quote=full_quote)
    if query_string:
        _add('?')
        _add(query_string)

    # Add fragment if present
    if self.fragment:
        _add('#')
        _add(quote_fragment_part(self.fragment, full_quote=full_quote))

    return u''.join(parts)
