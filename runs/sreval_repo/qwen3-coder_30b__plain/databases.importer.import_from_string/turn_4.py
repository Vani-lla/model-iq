def import_from_string(import_str: str) -> typing.Any:
    module_str, _, attrs_str = import_str.partition(":")
    if not module_str or not attrs_str:
        message = (
            'Import string "{import_str}" must be in format "<module>:<attribute>".'
        )
        raise ImportFromStringError(message.format(import_str=import_str))

    try:
        module = importlib.import_module(module_str)
    except ImportError as exc:
        if exc.name != module_str:
            raise exc from None
        message = 'Could not import module "{module_str}".'
        raise ImportFromStringError(message.format(module_str=module_str))

    # Resolve nested attributes
    obj = module
    attrs = attrs_str.split(".")
    
    for attr in attrs:
        try:
            obj = getattr(obj, attr)
        except AttributeError:
            message = 'Attribute "{attr}" not found in "{import_str}".'
            raise ImportFromStringError(message.format(attr=attr, import_str=import_str))
    
    return obj
