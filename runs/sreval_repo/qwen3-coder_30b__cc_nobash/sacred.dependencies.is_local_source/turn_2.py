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
        True if the module file is local to the experiment directory, False otherwise
    """
    # Convert both paths to absolute paths for comparison
    abs_filename = os.path.abspath(filename)
    abs_experiment_path = os.path.abspath(experiment_path)

    # Check if the file is within the experiment directory or one of its subdirectories
    # We need to ensure that we're checking properly with a trailing separator to avoid
    # false matches (e.g., /home/user/experiment vs /home/user/experiments)
    experiment_path_with_sep = abs_experiment_path + os.sep

    return abs_filename.startswith(experiment_path_with_sep)
