def is_local_source(filename, modname, experiment_path):
    """Check if a given module file belongs to a specific experiment directory.

    Parameters
    ----------
    filename : str
        Path to the module file
    modname : str
        Name of the module
    experiment_path : str
        Path to the experiment directory

    Returns
    -------
    bool
        True if the module file belongs to the experiment directory, False otherwise
    """
    # If the filename is None or doesn't exist, it's not a local source
    if not filename or not os.path.exists(filename):
        return False

    # Get the absolute path of the experiment directory
    experiment_path = os.path.abspath(experiment_path)

    # Get the absolute path of the module file
    module_path = os.path.abspath(filename)

    # Check if the module path starts with the experiment path (meaning it's local)
    if not module_path.startswith(experiment_path):
        return False

    # If we get here, the file is within the experiment directory
    # Convert the relative path to module parts and compare with modname
    try:
        rel_path = os.path.relpath(module_path, experiment_path)
    except ValueError:
        # This shouldn't happen since we already checked that module_path starts with experiment_path
        return False

    # Convert the relative path to module parts (similar to convert_path_to_module_parts function)
    def convert_path_to_module_parts(path):
        """Convert a path to module name parts."""
        parts = []

        # Handle __init__.py files specially - remove trailing __init__.py
        if path.endswith('__init__.py') or path.endswith('__init__.pyc'):
            path = os.path.dirname(path)

        # Remove file extension
        if path.endswith(('.py', '.pyc')):
            path = path[:-3]  # Remove .py or .pyc

        # Split path into components
        while path and path != '.':
            head, tail = os.path.split(path)
            if tail:  # Only add non-empty tails
                parts.insert(0, tail)
            path = head

        return parts

    # Get the module parts from the relative path
    path_parts = convert_path_to_module_parts(rel_path)

    # Get the module name parts
    mod_parts = modname.split('.')

    # Check if they match exactly or handle reverse comparison for __init__.py cases
    if path_parts == mod_parts:
        return True

    # Handle special case: if path is shorter than mod_parts (e.g., __init__.py representing a package)
    # and the last parts of mod_parts match the path_parts, it's also valid
    if len(path_parts) < len(mod_parts):
        # Check if the end of mod_parts matches path_parts
        if path_parts == mod_parts[-len(path_parts):]:
            return True

    return False
