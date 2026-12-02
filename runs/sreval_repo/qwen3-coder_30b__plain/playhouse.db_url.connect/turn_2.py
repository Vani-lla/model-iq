def connect(url, unquote_password=False, **connect_params):
    from urllib.parse import urlparse
    parsed = urlparse(url)
    
    # Convert parsed URL components into a dictionary of connection parameters
    connect_kwargs = {}
    
    # Handle database name (from path)
    if parsed.path:
        # Remove leading slash and handle potential query string in path
        path_parts = parsed.path[1:].split('?')
        connect_kwargs['database'] = path_parts[0]
    
    # Handle username
    if parsed.username:
        connect_kwargs['user'] = parsed.username
    
    # Handle password
    if parsed.password:
        connect_kwargs['password'] = parsed.password
        if unquote_password:
            from urllib.parse import unquote
            connect_kwargs['password'] = unquote(connect_kwargs['password'])
    
    # Handle host
    if parsed.hostname:
        connect_kwargs['host'] = parsed.hostname
    
    # Handle port
    if parsed.port:
        connect_kwargs['port'] = parsed.port
    
    # Handle scheme-specific parameters
    if parsed.scheme == 'mysql' and 'password' in connect_kwargs:
        connect_kwargs['passwd'] = connect_kwargs.pop('password')
    elif 'sqlite' in parsed.scheme and not connect_kwargs.get('database'):
        connect_kwargs['database'] = ':memory:'
    
    # Handle query string parameters
    if parsed.query:
        from urllib.parse import parse_qsl
        qs_args = parse_qsl(parsed.query, keep_blank_values=True)
        for key, value in qs_args:
            # Convert string values to appropriate types
            if value.lower() == 'false':
                value = False
            elif value.lower() == 'true':
                value = True
            elif value.isdigit():
                value = int(value)
            elif '.' in value and all(p.isdigit() for p in value.split('.', 1)):
                try:
                    value = float(value)
                except ValueError:
                    pass
            elif value.lower() in ('null', 'none'):
                value = None
            
            connect_kwargs[key] = value
    
    # Add any additional connection parameters passed directly
    connect_kwargs.update(connect_params)
    
    return connect_kwargs
