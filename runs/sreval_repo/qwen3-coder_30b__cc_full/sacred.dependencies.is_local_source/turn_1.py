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

    # Ensure experiment_path ends with a separator to properly check containment
    if not experiment_path.endswith(os.sep):
        experiment_path += os.sep

    # Check if the module path starts with the experiment path
    return module_path.startswith(experiment_path)
