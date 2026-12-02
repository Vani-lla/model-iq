def import_from_string(import_str: str) -> typing.Any:
    try:
        module_str, _, attr_str = import_str.partition(':')
        if not module_str or not attr_str:
            raise ImportFromStringError(
                f'Import string "{import_str}" must be in the format "<module>:<attribute>"'
            )

        module = importlib.import_module(module_str)
        attributes = attr_str.split('.')
        obj = module
        for attr in attributes:
            try:
                obj = getattr(obj, attr)
            except AttributeError:
                raise ImportFromStringError(
                    f'Module "{module_str}" has no attribute "{attr_str}"'
                )
        return obj
    except (ImportError, ValueError) as e:
        raise ImportFromStringError(
            f'Cannot import "{import_str}": {str(e)}'
        )
