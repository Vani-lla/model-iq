def import_from_string(import_str: str) -> typing.Any:
    """
    Import an attribute from a module using a string in the format "<module>:<attribute>".
    
    Args:
        import_str (str): String in the format "module:attribute"
        
    Returns:
        The imported attribute
        
    Raises:
        ImportFromStringError: If the import string is invalid or attribute cannot be imported
    """
    try:
        module_str, attribute_str = import_str.split(':', 1)
    except ValueError:
        raise ImportFromStringError(
            f'Import string "{import_str}" must be in the format "module:attribute"'
        )
    
    try:
        module = importlib.import_module(module_str)
        attribute = getattr(module, attribute_str)
        return attribute
    except (ImportError, AttributeError) as e:
        raise ImportFromStringError(
            f'Cannot import "{import_str}": {str(e)}'
        )
