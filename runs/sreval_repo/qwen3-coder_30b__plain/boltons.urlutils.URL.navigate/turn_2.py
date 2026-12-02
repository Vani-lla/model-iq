def navigate(self, dest):
    """
    Navigate from the current URL to a destination URL.
    
    Args:
        dest: The destination URL, either as a string or URL object
        
    Returns:
        URL: A new URL object representing the navigation result
    """
    orig_dest = None
    if not isinstance(dest, URL):
        dest, orig_dest = URL(dest), dest
    
    if dest.scheme and dest.host:
        # absolute URLs replace everything, but don't make an
        # extra copy if we don't have to
        return URL(dest) if orig_dest is None else dest
    
    query_params = dest.query_params

    if dest.path:
        if dest.path.startswith(u'/'):
            new_path_parts = list(dest.path_parts)
        else:
            new_path_parts = list(self.path_parts[:-1]) \
                           + list(dest.path_parts)
    else:
        new_path_parts = list(self.path_parts)
        if not query_params:
            query_params = self.query_params

    ret = self.from_parts(scheme=dest.scheme or self.scheme,
                          host=dest.host or self.host,
                          port=dest.port or self.port,
                          path_parts=new_path_parts,
                          query_params=query_params,
                          fragment=dest.fragment,
                          username=dest.username or self.username,
                          password=dest.password or self.password)
    return ret
