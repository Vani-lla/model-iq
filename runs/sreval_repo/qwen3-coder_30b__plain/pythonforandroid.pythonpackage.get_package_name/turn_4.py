def get_package_name(dependency, use_cache=True):
    """Get the package name for a given dependency.
    
    Args:
        dependency: The package dependency (e.g., "pillow", "https://example.com/package.tar.gz")
        use_cache: If True (default), use cached results if available and not expired.
                  If False, always fetch a new package name.
    
    Returns:
        The package name as a string
    """
    def timestamp():
        try:
            return time.monotonic()
        except AttributeError:
            return time.time()  # Python 2.
    
    if use_cache:
        try:
            value = package_name_cache[dependency]
            if value[0] + 600.0 > timestamp():  # 10 minute cache
                return value[1]
        except KeyError:
            pass
    
    result = _extract_info_from_package(dependency, extract_type="name")
    
    if use_cache:
        package_name_cache[dependency] = (timestamp(), result)
    
    return result
