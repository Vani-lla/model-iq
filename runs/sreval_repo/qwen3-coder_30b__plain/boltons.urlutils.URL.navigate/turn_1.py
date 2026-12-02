def navigate(self, dest):
    """Navigate from the current URL to a specified destination URL.
    
    This method creates a new URL object by resolving the destination
    against the current URL, similar to how web browsers handle relative
    URLs. It follows RFC 3986 Section 5 for URL resolution.
    
    Args:
        dest (str or URL): The destination URL or path to navigate to.
        
    Returns:
        URL: A new URL object representing the resolved navigation.
        
    >>> url = URL('http://example.com/path/to/resource/')
    >>> new_url = url.navigate('../other')
    >>> print(new_url.to_text())
    http://example.com/path/other
    """
    if isinstance(dest, URL):
        dest = dest.to_text()
    
    # If destination is absolute, return it as a new URL
    if ':' in dest and not dest.startswith('//'):
        return URL(dest)
    
    # Handle fragment-only URLs
    if dest.startswith('#'):
        new_url = URL(self.to_text())
        new_url.fragment = dest[1:]
        return new_url
    
    # Handle query-only URLs
    if dest.startswith('?'):
        new_url = URL(self.to_text())
        new_url._query = dest[1:]
        return new_url
    
    # Handle scheme-relative URLs
    if dest.startswith('//'):
        new_url = URL(self.to_text())
        new_url.scheme = ''
        new_url._netloc_sep = '//'
        new_url.path_parts = tuple([unquote(p) if '%' in p else p 
                                   for p in to_unicode(dest[2:]).split(u'/')])
        return new_url
    
    # Handle relative paths
    new_url = URL(self.to_text())
    
    # If destination starts with '/', it's absolute relative to the host
    if dest.startswith('/'):
        new_url.path_parts = tuple([unquote(p) if '%' in p else p 
                                   for p in to_unicode(dest).split(u'/')])
    else:
        # For relative paths, we need to resolve against current path
        current_path_parts = list(new_url.path_parts)
        
        # Remove the last part if it's not empty (i.e., not a directory)
        if current_path_parts and current_path_parts[-1] != '':
            current_path_parts.pop()
            
        # Add the destination parts
        dest_parts = [unquote(p) if '%' in p else p 
                     for p in to_unicode(dest).split(u'/')]
        current_path_parts.extend(dest_parts)
        
        new_url.path_parts = tuple(current_path_parts)
    
    # Normalize the path to resolve '.' and '..' segments
    new_url.normalize()
    
    return new_url
