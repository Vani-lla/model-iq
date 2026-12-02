def navigate(self, dest):
    # Only handle relative URL navigation, assume dest is already a URL object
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
    
    # Normalize the resulting URL object
    ret.normalize()
    return ret
