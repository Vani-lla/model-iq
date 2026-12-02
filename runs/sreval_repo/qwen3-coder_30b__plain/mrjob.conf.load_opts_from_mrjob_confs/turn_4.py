def load_opts_from_mrjob_confs(runner_alias, conf_paths=None):
    if conf_paths is None:
        return [(None, {})]
    else:
        results = []
        for path in conf_paths:
            # Load options from this config file for the runner alias
            file_results = load_opts_from_mrjob_conf(runner_alias, conf_path=path)
            results.extend(file_results)
        
        # Check if we found any configurations for this runner alias
        # If all values are empty dicts, log a warning
        all_empty = all(values == {} for _, values in results)
        if all_empty and runner_alias is not None:
            log.warning('No configs specified for runner %s' % runner_alias)
            
        return results
