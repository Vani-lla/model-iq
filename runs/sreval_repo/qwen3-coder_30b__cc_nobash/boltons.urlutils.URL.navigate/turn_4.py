def navigate(self, dest):
    """Return a new URL object by navigating from the current URL to a specified destination.

    The destination can be:
    - A string representing a relative or absolute URL
    - Another URL object

    This method follows RFC 3986 rules for URL resolution.
    """
    # Convert dest to URL object if it's a string
    if not isinstance(dest, URL):
        dest = URL(dest)

    # If dest is already an absolute URL, return it as a new URL object
    if dest.scheme and dest.host:
        result = URL(dest.to_text())
        result.normalize()
        return result

    # Handle absolute paths (starting with /) - replace path but keep other components
    if dest.path and dest.path.startswith('/'):
        new_url = URL(self.to_text())
        new_url.path_parts = tuple([unquote(p) if '%' in p else p 
                                   for p in to_unicode(dest.path).split(u'/')])
        # Preserve other components from current URL
        new_url.scheme = self.scheme
        new_url.host = self.host
        new_url.port = self.port
        new_url.username = self.username
        new_url.password = self.password
        new_url.fragment = dest.fragment or self.fragment
        new_url.query_params = dest.query_params or self.query_params
        new_url.normalize()
        return new_url

    # For relative paths, resolve them against the current path
    # Get the current directory (everything except the last part of the path)
    current_path_parts = list(self.path_parts)

    # If the current path ends with a filename (not ending with /), 
    # treat it as a file and get its directory for resolution
    if current_path_parts and current_path_parts[-1] != '':
        current_dir_parts = current_path_parts[:-1]
    else:
        current_dir_parts = current_path_parts

    # Build the new path by resolving relative components
    new_path_parts = list(current_dir_parts)

    # Process destination path parts
    if dest.path:
        dest_parts = [p for p in to_unicode(dest.path).split('/') if p]
        for part in dest_parts:
            if part == '.':
                continue  # Current directory, do nothing
            elif part == '..':
                # Go up one level if possible
                if new_path_parts and new_path_parts != ['']:
                    new_path_parts.pop()
            else:
                new_path_parts.append(part)

    # Create the new URL with resolved path
    new_url = URL(self.to_text())
    new_url.path_parts = tuple(new_path_parts)
    new_url.fragment = dest.fragment or self.fragment
    new_url.query_params = dest.query_params or self.query_params
    new_url.normalize()
    return new_url
