def connect(url, unquote_password=False, **connect_params):
    """
    Parse a database URL string to extract its components and return
    the appropriate database class with connection parameters.
    
    :param url: Database URL string to parse
    :param unquote_password: Whether to unquote the password component
    :param connect_params: Additional connection parameters to override URL values
    :return: Database class instance with parsed connection parameters
    """
    parsed = urlparse(url)
    connect_kwargs = parseresult_to_dict(parsed, unquote_password)
    
    # Update with any additional connection parameters
    connect_kwargs.update(connect_params)
    
    # Get the database class based on scheme
    db_class = schemes.get(parsed.scheme)
    if not db_class:
        raise ValueError('Unknown database scheme: %s' % parsed.scheme)
    
    return db_class(**connect_kwargs)
