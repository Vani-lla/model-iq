def translate_jobconf_dict(jobconf, hadoop_version=None):
    """Translate the configuration property names in a jobconf dictionary
    to those accepted by a specified Hadoop version.

    :param dict jobconf: A dictionary of job configuration properties
    :param str hadoop_version: The target Hadoop version (e.g. '1.0', '2.0')
    :return: A new dictionary with translated property names
    """
    if hadoop_version is None:
        return jobconf.copy()

    result = {}
    for key, value in jobconf.items():
        translated_key = translate_jobconf(key, hadoop_version)
        if translated_key != key:
            log.debug('Translated jobconf property %r to %r for Hadoop %s' %
                      (key, translated_key, hadoop_version))
        result[translated_key] = value
    return result
