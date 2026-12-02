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
        True if the module file belongs to the experiment directory, False otherwise
    """
    # If the module is a builtin or part of the standard library, it's not local
    if modname in MODULE_BLACKLIST:
        return False
    
    # Get the absolute path of the experiment directory
    exp_path = os.path.abspath(experiment_path)
    
    # Get the absolute path of the module file
    mod_path = os.path.abspath(filename)
    
    # Check if the module file is within the experiment directory
    try:
        # Use os.path.commonpath to check if mod_path is under exp_path
        common_path = os.path.commonpath([exp_path, mod_path])
        return common_path == exp_path
    except ValueError:
        # If paths are on different drives (on Windows), they can't have a common path
        return False
