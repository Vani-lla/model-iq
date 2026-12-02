def to_text(self, full_quote=False):
    parts = []
    _add = parts.append

    if self.scheme:
        _add(self.scheme)
        _add(':')

    if self.uses_netloc:
        _add('//')
        _add(self.get_authority(full_quote=full_quote, with_userinfo=True))

    _add(self.path)

    if self.query_params:
        _add('?')
        _add(self.query_params.to_text())

    if self.fragment:
        _add('#')
        _add(self.fragment)

    return u''.join(parts)
