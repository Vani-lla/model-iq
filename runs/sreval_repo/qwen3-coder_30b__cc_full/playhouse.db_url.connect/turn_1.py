def connect(url, unquote_password=False, **connect_params):
    parsed = urlparse(url)
    db_class = schemes.get(parsed.scheme)
    if not db_class:
        raise ValueError('Unknown database scheme: %s' % parsed.scheme)

    connect_kwargs = parseresult_to_dict(parsed, unquote_password)
    connect_kwargs.update(connect_params)

    return db_class(**connect_kwargs)
