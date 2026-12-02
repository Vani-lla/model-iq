def import_from_string(import_str: str) -> typing.Any:
    try:
        module_str, attribute_str = import_str.split(":", 1)
    except ValueError:
        raise ImportFromStringError(
            f'Import string "{import_str}" must be in format "<module>:<attribute>".'
        )

    # Check if the attribute part is empty (e.g., 'example:' or 'example::')
    if not attribute_str:
        raise ImportFromStringError(
            f'Import string "{import_str}" must be in format "<module>:<attribute>".'
        )

    try:
        module = importlib.import_module(module_str)
    except ImportError as e:
        # Re-raise the original ImportError if it's not a ModuleNotFoundError
        # This handles cases like when there's an import error inside the module being imported
        if "No module named" in str(e):
            raise ImportFromStringError(f'Could not import module "{module_str}".')
        else:
            raise e

    # Handle nested attributes (e.g., "module:Class.method")
    attributes = attribute_str.split(".")
    try:
        attribute = module
        for attr in attributes:
            attribute = getattr(attribute, attr)
    except AttributeError:
        raise ImportFromStringError(
            f'Attribute "{attribute_str}" not found in module "{module_str}".'
        )

    return attribute
