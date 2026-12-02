def connect(url, unquote_password=False, **connect_params):
    """
    Parse a database URL and return a configured database instance.
    
    Args:
        url (str): Database URL to parse
        unquote_password (bool): Whether to unquote the password
        **connect_params: Additional connection parameters to override URL ones
        
    Returns:
        Database instance configured with parsed connection parameters
    """
    # Parse the URL
    parsed = urlparse(url)
    
    # Get connection parameters from URL
    connect_kwargs = parseresult_to_dict(parsed, unquote_password)
    
    # Update with any additional parameters passed directly
    connect_kwargs.update(connect_params)
    
    # Get the appropriate database class based on scheme
    db_class = schemes.get(parsed.scheme)
    if not db_class:
        raise ValueError(f"Unsupported database scheme: {parsed.scheme}")
    
    try:
        # Instantiate and return the database instance
        return db_class(**connect_kwargs)
    except ImportError as e:
        raise ImportError(f"Failed to import required database library for scheme '{parsed.scheme}': {str(e)}")
