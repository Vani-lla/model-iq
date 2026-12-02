def get_package_name(dependency):
    global package_name_cache
    try:
        package_name_cache
    except NameError:
        package_name_cache = {}

    try:
        return package_name_cache[dependency]
    except KeyError:
        pass
    result = _extract_info_from_package(dependency, extract_type="name")
    package_name_cache[dependency] = result
    return result
