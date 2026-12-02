def load_opts_from_mrjob_confs(runner_alias, conf_paths=None):
    """Load configuration options for a specified runner from mrjob config files.

    :type runner_alias: str
    :param runner_alias: String identifier of the runner type, e.g. ``emr``,
                         ``local``, etc.
    :type conf_paths: list
    :param conf_paths: List of paths to config files to load. If None, uses
                       :py:func:`find_mrjob_conf` to find the default config file.

    Returns a list of (path, values) tuples, where path is the path to the
    config file and values is a dict of options for that runner.
    """
    if conf_paths is None:
        conf_paths = [find_mrjob_conf()]

    # Handle case where no config files are found
    if not conf_paths:
        return [(None, {})]

    # Load from each config file
    result = []
    already_loaded = []

    for conf_path in conf_paths:
        if conf_path is None:
            continue

        try:
            # Expand the path
            expanded_path = _expanded_mrjob_conf_path(conf_path)

            # Load options from this config file
            opts_from_this_conf = _load_opts_from_mrjob_conf(
                runner_alias, expanded_path, already_loaded)

            result.extend(opts_from_this_conf)
        except (IOError, OSError):
            # If a specific config file is missing, include it as (None, {})
            # This matches the behavior of load_opts_from_mrjob_conf
            result.append((None, {}))

    # Log warning if runner_alias is specified and no configs were found
    if runner_alias and not any(conf for path, conf in result):
        log.warning('No configs specified for %s runner' % runner_alias)

    return result
