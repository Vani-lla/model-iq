def translate_jobconf_dict(jobconf, hadoop_version=None):
    """Translate the configuration property names in a jobconf dictionary
    to those accepted by a specified Hadoop version.

    :param dict jobconf: jobconf dictionary
    :param string hadoop_version: Hadoop version (e.g. '2.0', '1.0')
    :returns: new jobconf dictionary with translated property names

    If *hadoop_version* is None, no translation occurs.
    """
    if hadoop_version is None:
        return jobconf.copy()

    new_jobconf = {}
    for key, value in jobconf.items():
        new_key = translate_jobconf(key, hadoop_version)
        new_jobconf[new_key] = value
    return new_jobconf
