def navigate(self, dest):
    orig_dest = None
    if not isinstance(dest, URL):
        dest, orig_dest = URL(dest), dest
    
    # If destination is absolute (has scheme and host), return it directly
    if dest.scheme and dest.host:
        return URL(dest) if orig_dest is None else dest
    
    # Handle relative URL navigation
    query_params = dest.query_params
    
    if dest.path:
        if dest.path.startswith(u'/'):
            # Absolute path in destination - replace current path
            new_path_parts = list(dest.path_parts)
        else:
            # Relative path in destination - append to current path (excluding last part)
            new_path_parts = list(self.path_parts[:-1]) + list(dest.path_parts)
    else:
        # No path in destination - preserve current path
        new_path_parts = list(self.path_parts)
        # If no query params in dest, inherit from current URL
        if not query_params:
            query_params = self.query_params

    ret = self.from_parts(
        scheme=dest.scheme or self.scheme,
        host=dest.host or self.host,
        port=dest.port or self.port,
        path_parts=new_path_parts,
        query_params=query_params,
        fragment=dest.fragment,
        username=dest.username or self.username,
        password=dest.password or self.password
    )
    
    ret.normalize()
    return ret
