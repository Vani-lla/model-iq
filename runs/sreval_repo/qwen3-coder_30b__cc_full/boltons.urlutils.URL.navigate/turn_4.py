def navigate(self, dest):
    """Return a new URL object by navigating from the current URL to a specified destination.

    The destination can be:
    - A relative path (e.g., 'subdir/file.html')
    - An absolute path (e.g., '/absolute/path')
    - A full URL (e.g., 'http://example.com/path')
    - A fragment identifier (e.g., '#section1')

    This method follows RFC 3986 path resolution rules.
    """
    # Create a copy of the current URL to avoid modifying it
    new_url = URL(self.to_text())

    # If dest is a full URL, return it directly
    if isinstance(dest, URL):
        return dest
    elif '://' in dest:
        return URL(dest)

    # Handle fragment-only navigation
    if dest.startswith('#'):
        new_url.fragment = dest[1:]
        return new_url

    # Handle absolute path navigation (starting with /)
    if dest.startswith('/'):
        # Reset the path to the new absolute path
        new_url.path_parts = tuple([p for p in dest.split('/') if p or not dest.endswith('/')])
        return new_url

    # Handle relative path navigation - follow RFC 3986 Section 5.2
    # Get current path and resolve against destination
    current_path_parts = list(new_url.path_parts)

    # For proper RFC 3986 resolution, we need to determine if we're in a directory or file
    # If the last part is empty (trailing slash), we're in a directory
    # If the last part is not empty, we're in a file and should remove it for relative resolution

    if current_path_parts and current_path_parts[-1] == '':
        # We're in a directory (trailing slash)
        # Keep the path as-is for relative resolution
        pass
    else:
        # We're in a file, remove the filename part for proper relative resolution
        if len(current_path_parts) > 1 or (len(current_path_parts) == 1 and current_path_parts[0] != ''):
            current_path_parts = current_path_parts[:-1]

    # Add the new path parts
    dest_parts = [p for p in dest.split('/') if p or not dest.endswith('/')]
    current_path_parts.extend(dest_parts)

    # Resolve dot segments (./ and ../) - this handles the RFC 3986 path resolution
    resolved_parts = resolve_path_parts(current_path_parts)

    # Set the new path
    new_url.path_parts = tuple(resolved_parts)

    # Normalize the resulting URL to ensure canonical form
    new_url.normalize()

    return new_url
