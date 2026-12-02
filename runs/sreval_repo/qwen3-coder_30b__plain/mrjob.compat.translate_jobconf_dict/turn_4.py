def translate_jobconf_dict(jobconf, hadoop_version=None):
    translated_jobconf = jobconf.copy()
    translation_warnings = {}

    # Translate jobconf variables to the specified Hadoop version
    for key in list(translated_jobconf.keys()):
        if hadoop_version:
            translated_key = translate_jobconf(key, hadoop_version)
            if translated_key != key:
                # Store the warning for logging
                translation_warnings[key] = translated_key
                # Add the translated key-value pair to the dictionary
                translated_jobconf[translated_key] = translated_jobconf.pop(key)
    
    # Log warnings if any translations occurred
    if translation_warnings:
        log.warning("Detected hadoop configuration property names that"
                    " do not match hadoop version %s:"
                    "\nThe have been translated as follows\n %s",
                    hadoop_version,
                    '\n'.join([
                        "%s: %s" % (variable, variant) for variable, variant
                        in sorted(translation_warnings.items())]))

    return translated_jobconf
