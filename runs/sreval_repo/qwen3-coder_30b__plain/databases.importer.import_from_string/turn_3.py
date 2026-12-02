def import_from_string(import_str: str) -> typing.Any:
    module_str, _, attrs_str = import_str.partition(":")
    if not module_str or not attrs_str:
        message = (
            'Import string "{import_str}" must be in format "<module>:<attribute>".'
        )
        raise ImportFromStringError(message.format(import_str=import_str))
    
    try:
        module = importlib.import_module(module_str)
    except ImportError as e:
        raise ImportFromStringError(f"Cannot import module '{module_str}': {str(e)}")
    
    # Get the attribute from the module
    try:
        obj = module
        for attr in attrs_str.split("."):
            obj = getattr(obj, attr)
        return obj
    except AttributeError as e:
        raise ImportFromStringError(f"Cannot import '{attrs_str}' from module '{module_str}': {str(e)}")
