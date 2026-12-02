def translate_jobconf_dict(jobconf, hadoop_version=None):
    """Translate the configuration property names in a jobconf dictionary
    to those accepted by a specified Hadoop version.

    :param dict jobconf: The jobconf dictionary to translate
    :param str hadoop_version: The target Hadoop version (e.g. '1.0', '2.0')
    :return: A new dictionary with translated keys
    """
    if hadoop_version is None:
        raise TypeError("hadoop_version must be specified")

    translated_jobconf = {}
    translation_warnings = {}

    for key, value in jobconf.items():
        # Translate the key to the target Hadoop version
        translated_key = translate_jobconf(key, hadoop_version)

        # If the key was already using a different version, add to warnings
        if key != translated_key:
            translation_warnings[key] = translated_key

        translated_jobconf[translated_key] = value

    # Generate warning if there were translations
    if translation_warnings and hadoop_version:
        log.warning("Detected hadoop configuration property names that"
                    " do not match hadoop version %s:"
                    "\nThe have been translated as follows\n %s",
                    hadoop_version,
                    '\n'.join([
                        "%s: %s" % (variable, variant) for variable, variant
                        in sorted(translation_warnings.items())]))

    return translated_jobconf
