def get_package_name(dependency,
                     use_cache=True):

    """ Retrieve the package name for a given dependency.

        The dependency may be specified in any way that is permitted
        in a requirements.txt file or install_requires=[] listing.

        Examples:

           # Getting package name from pip reference:
           from pythonforandroid.pythonpackage import get_package_name
           print(get_package_name("pillow"))
           # Outputs: "Pillow" (note the spelling!)

           # Get package name from arbitrary package source:
           from pythonforandroid.pythonpackage import get_package_name
           print(get_package_name("/some/local/project/folder/"))
           # Outputs package name

        NOTE: This function uses caching by default. If you want to
        disable caching, set use_cache=False.
    """

    if use_cache and dependency in package_name_cache:
        # Check if the cached value is less than 10 minutes old
        import time
        current_time = time.time()
        cached_time, cached_value = package_name_cache[dependency]
        
        # If cached value is older than 10 minutes (600 seconds), fetch fresh
        if current_time - cached_time < 600:
            return cached_value
    
    result = _extract_info_from_package(
        dependency, extract_type="name"
    )

    if use_cache:
        import time
        package_name_cache[dependency] = (time.time(), result)

    return result
