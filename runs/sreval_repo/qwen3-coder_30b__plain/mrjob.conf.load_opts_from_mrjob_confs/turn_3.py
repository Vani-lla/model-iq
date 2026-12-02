def load_opts_from_mrjob_confs(runner_alias, conf_paths=None):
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

    if runner_alias and not any(conf for path, conf in results):
        log.warning('No configs specified for %s runner' % runner_alias)

    return results
