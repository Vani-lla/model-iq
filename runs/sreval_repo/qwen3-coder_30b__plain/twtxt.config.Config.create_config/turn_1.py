def create_config(cls, cfgfile, nick, twtfile, twturl, disclose_identity, add_news):
    """Create a new configuration file at the specified path with user-supplied parameters.

    :param str cfgfile: full path to the config file to create
    :param str nick: nickname for the user
    :param str twtfile: path to the local twtxt file
    :param str twturl: URL to the remote twtxt file
    :param bool disclose_identity: whether to disclose identity in twtxt
    :param bool add_news: whether to add news sources
    """
    config_parser = configparser.ConfigParser()
    
    # Set up default configuration
    config_parser["twtxt"] = {
        "nick": nick,
        "twtfile": twtfile,
        "twturl": twturl,
        "disclose_identity": str(disclose_identity).lower(),
    }
    
    if add_news:
        config_parser["news"] = {
            "sources": "https://twtxt.net/twtxt/news.txt"
        }
    
    # Ensure config directory exists
    config_dir = os.path.dirname(cfgfile)
    if config_dir and not os.path.exists(config_dir):
        os.makedirs(config_dir)
    
    # Write configuration to file
    with open(cfgfile, "w") as config_file:
        config_parser.write(config_file)
    
    return cls.from_file(cfgfile)
