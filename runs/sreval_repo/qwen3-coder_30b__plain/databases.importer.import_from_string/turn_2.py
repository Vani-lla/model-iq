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
    if not isinstance(import_str, str):
        raise ImportFromStringError(
            f'Import string "{import_str}" must be a string'
        )
    
    if ':' not in import_str:
        raise ImportFromStringError(
            f'Import string "{import_str}" must be in the format "module:attribute"'
        )
    
    try:
        module_str, attribute_str = import_str.split(':', 1)
    except ValueError:
        raise ImportFromStringError(
            f'Import string "{import_str}" must be in the format "module:attribute"'
        )
    
    # Check for empty module or attribute
    if not module_str:
        raise ImportFromStringError(
            f'Import string "{import_str}" must be in the format "module:attribute" - module cannot be empty'
        )
    
    if not attribute_str:
        raise ImportFromStringError(
            f'Import string "{import_str}" must be in the format "module:attribute" - attribute cannot be empty'
        )
    
    try:
        module = importlib.import_module(module_str)
        attribute = getattr(module, attribute_str)
        return attribute
    except (ImportError, AttributeError) as e:
        raise ImportFromStringError(
            f'Cannot import "{import_str}": {str(e)}'
        )
