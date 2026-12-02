def load_opts_from_mrjob_confs(runner_alias, conf_paths=None):
    """
    Load options from mrjob.conf files for a specific runner.
    
    If a list of config file paths is provided, load options only from those files;
    otherwise, load from the default config file locations.
    
    :type runner_alias: str
    :param runner_alias: String identifier of the runner type, e.g. 'emr',
                         'local', etc.
    :type conf_paths: list
    :param conf_paths: List of paths to config files to load from. If None,
                       load from default locations.
    :return: List of (path, values) tuples
    """
    if conf_paths is None:
        results = load_opts_from_mrjob_conf(runner_alias)
    else:
        # don't include conf files that were loaded earlier in conf_paths
        already_loaded = []

        # load configs in reversed order so that order of conf paths takes
        # precedence over inheritance
        results = []

        for path in reversed(conf_paths):
            results = load_opts_from_mrjob_conf(
                runner_alias, path, already_loaded=already_loaded) + results

    return results
