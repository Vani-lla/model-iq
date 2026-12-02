def connect(url, unquote_password=False, **connect_params):
    parsed = urlparse(url)
    connect_kwargs = parseresult_to_dict(parsed, unquote_password)

    # Update with any additional connection parameters passed in
    connect_kwargs.update(connect_params)

    # Get the database class based on the scheme
    db_class = schemes.get(parsed.scheme)
    if not db_class:
        raise ValueError('Unknown database scheme: %s' % parsed.scheme)

    return db_class(**connect_kwargs)
