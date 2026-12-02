def get_package_name(dependency,
                     use_cache=True):
    """ Retrieve the package name for a given dependency.
        The dependency can be a package name, path to local folder,
        or any reference that is permitted in a requirements.txt file.
    """
    if use_cache and dependency in package_name_cache:
        name, timestamp = package_name_cache[dependency]
        # Check if cache is less than 10 minutes old (600 seconds)
        if time.time() - timestamp < 600:
            return name

    name = _extract_info_from_package(
        dependency, extract_type="name"
    )

    if use_cache:
        package_name_cache[dependency] = (name, time.time())

    return name
