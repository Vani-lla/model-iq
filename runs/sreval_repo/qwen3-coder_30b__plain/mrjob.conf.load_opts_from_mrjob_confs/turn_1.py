def load_opts_from_mrjob_confs(runner_alias, conf_paths=None):
    """Load configuration options for a specified runner from mrjob config files.

    :type runner_alias: str
    :param runner_alias: String identifier of the runner type, e.g. ``emr``,
                         ``local``, etc.
    :type conf_paths: list
    :param conf_paths: List of paths to load configs from. If None, uses the
                       default config file locations.

    Returns a dictionary of configuration options for the specified runner.
    """
    if conf_paths is None:
        # Use default config file locations
        conf_paths = [find_mrjob_conf()]
    
    # Handle the case where no config files were found
    if not conf_paths or all(path is None for path in conf_paths):
        return {}
    
    # Load options from each config file
    all_opts = []
    already_loaded = []
    
    for conf_path in conf_paths:
        if conf_path is not None:
            opts = _load_opts_from_mrjob_conf(runner_alias, conf_path, already_loaded)
            all_opts.extend(opts)
    
    # Combine all options, with later files taking precedence
    result = {}
    for path, values in all_opts:
        if values:  # Only merge non-empty values
            result.update(values)
    
    return result
