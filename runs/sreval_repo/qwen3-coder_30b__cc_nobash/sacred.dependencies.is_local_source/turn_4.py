def is_local_source(filename, modname, experiment_path):
    """Check if a given module file belongs to a specific experiment directory.

    Parameters
    ----------
    filename : str
        The path to the module file
    modname : str
        The name of the module
    experiment_path : str
        The path to the experiment directory

    Returns
    -------
    bool
        True if the module file is local to the experiment directory and its relative path
        matches the provided module name when converted to module notation, False otherwise
    """
    # Convert both paths to absolute paths for comparison
    abs_filename = os.path.abspath(filename)
    abs_experiment_path = os.path.abspath(experiment_path)

    # Check if the file is within the experiment directory or one of its subdirectories
    # We need to ensure that we're checking properly with a trailing separator to avoid
    # false matches (e.g., /home/user/experiment vs /home/user/experiments)
    experiment_path_with_sep = abs_experiment_path + os.sep

    if not abs_filename.startswith(experiment_path_with_sep):
        return False

    # Get the relative path from experiment directory to the file
    rel_path = os.path.relpath(abs_filename, abs_experiment_path)

    # Convert the relative path to module notation
    # Remove .py extension if present
    if rel_path.endswith('.py'):
        rel_path = rel_path[:-3]
    elif rel_path.endswith('.pyc'):
        rel_path = rel_path[:-4]

    # Replace path separators with dots to get module name
    module_from_path = rel_path.replace(os.sep, '.')

    # Handle __init__.py files specially - they should map to their parent directory's module name
    if module_from_path.endswith('.__init__'):
        module_from_path = module_from_path[:-9]  # Remove .__init__

    # Check if the computed module name matches the provided modname
    if module_from_path == modname:
        return True

    # If the relative path is shorter than the module name, check if the module name
    # ends with the relative path (for cases like __init__.py files)
    if len(module_from_path) < len(modname):
        # Check if modname ends with module_from_path
        if modname.endswith('.' + module_from_path):
            return True

    return False
