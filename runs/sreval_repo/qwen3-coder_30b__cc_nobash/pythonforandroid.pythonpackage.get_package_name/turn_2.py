def get_package_name(dependency):
    result = _extract_info_from_package(dependency, extract_type="name")
    return result
