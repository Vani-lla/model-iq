def navigate(self, dest):
    """Return a new URL object by navigating from the current URL to a specified destination.

    The destination can be:
    - A string representing a relative or absolute URL
    - Another URL object

    This method follows RFC 3986 rules for URL resolution.
    """
    # Convert dest to string if it's a URL object
    if isinstance(dest, URL):
        dest = dest.to_text()

    # If dest is already an absolute URL, return it as a new URL object
    if dest.startswith(('http://', 'https://', 'ftp://', 'ftps://')):
        return URL(dest)

    # Handle absolute paths (starting with /)
    if dest.startswith('/'):
        # Replace the entire path, preserving scheme, host, port
        new_url = URL(self.to_text())
        new_url.path_parts = tuple([unquote(p) if '%' in p else p 
                                   for p in to_unicode(dest).split(u'/')])
        return new_url

    # For relative paths, we need to resolve them properly against the current path
    # Get the current directory by removing the last part of the path (if it's a file)
    current_path_parts = list(self.path_parts)

    # If the path ends with a filename (not empty and not ending with /), 
    # treat it as a file and get its directory
    if current_path_parts and current_path_parts[-1] != '':
        # This is a file path, so we need to go up one level to get the directory
        current_dir_parts = current_path_parts[:-1]
    else:
        # This is already a directory path (ends with / or empty)
        current_dir_parts = current_path_parts

    # Build the new path by resolving relative components
    new_path_parts = list(current_dir_parts)

    # Split destination into parts and process them
    dest_parts = [p for p in to_unicode(dest).split('/') if p]

    # Process each part of the destination path
    for part in dest_parts:
        if part == '.':
            continue  # Current directory, do nothing
        elif part == '..':
            # Go up one level if possible
            if new_path_parts and new_path_parts != ['']:
                new_path_parts.pop()
            # Note: We don't go above root (no special handling needed)
        else:
            new_path_parts.append(part)

    # Create the new URL with resolved path
    new_url = URL(self.to_text())
    new_url.path_parts = tuple(new_path_parts)
    return new_url
