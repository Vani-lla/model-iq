def translate_jobconf_dict(jobconf, hadoop_version=None):
    translated_jobconf = jobconf.copy()
    warned_variables = set()

    for variable, value in jobconf.items():
        if hadoop_version:
            variants = [translate_jobconf(variable, hadoop_version)]
        else:
            variants = translate_jobconf_for_all_versions(variable)

        # Check if the original variable name is a known jobconf variable
        # If not, and we're translating for a specific version, warn about it
        if hadoop_version and variable not in _JOBCONF_MAP:
            if variable not in warned_variables:
                # Get all variants for this variable
                all_variants = translate_jobconf_for_all_versions(variable)
                # Create pairs of (original, translated) for the warning message
                variant_pairs = []
                for variant in sorted(all_variants):
                    if variant != variable:
                        variant_pairs.append(f"{variable}: {variant}")
                
                log.warning(
                    "Unknown jobconf variable '%s' not recognized by mrjob. "
                    "Hadoop version %s. Known variants:\n%s",
                    variable, 
                    hadoop_version,
                    '\n'.join(variant_pairs)
                )
                warned_variables.add(variable)

        for variant in variants:
            if variant in jobconf:
                # this happens if variant == variable or
                # if the variant was in jobconf to start with
                continue

            translated_jobconf[variant] = value

    return translated_jobconf
