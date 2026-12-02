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
        return package_name_cache[dependency]

    result = _extract_info_from_package(
        dependency, extract_type="name"
    )

    if use_cache:
        package_name_cache[dependency] = result

    return result
