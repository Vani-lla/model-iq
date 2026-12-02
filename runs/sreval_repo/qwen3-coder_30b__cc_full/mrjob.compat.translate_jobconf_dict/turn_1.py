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

    for key, value in jobconf.items():
        # Translate the key to the target Hadoop version
        translated_key = translate_jobconf(key, hadoop_version)
        translated_jobconf[translated_key] = value

    return translated_jobconf
