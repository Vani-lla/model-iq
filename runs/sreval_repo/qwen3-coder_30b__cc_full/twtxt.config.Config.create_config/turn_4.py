@classmethod
def create_config(cls, cfgfile, nick, twtfile, twturl, disclose_identity, add_news):
    """Create a new configuration file with the given parameters.

    :param str cfgfile: full path to the config file to create
    :param str nick: nickname for the user
    :param str twtfile: path to the local twtxt file
    :param str twturl: URL to the user's twtxt file
    :param bool disclose_identity: whether to disclose identity in tweets
    :param list add_news: list of news sources to add, or True to include default news
    """
    config_parser = configparser.ConfigParser()

    # Set up twtxt section
    config_parser.add_section("twtxt")
    config_parser.set("twtxt", "nick", nick)
    config_parser.set("twtxt", "twtfile", twtfile)
    if twturl:
        config_parser.set("twtxt", "twturl", twturl)
    config_parser.set("twtxt", "disclose_identity", str(disclose_identity).lower())

    # Set default values for other options
    config_parser.set("twtxt", "check_following", "true")
    config_parser.set("twtxt", "use_pager", "false")
    config_parser.set("twtxt", "use_cache", "true")
    config_parser.set("twtxt", "porcelain", "false")
    config_parser.set("twtxt", "character_limit", "0")
    config_parser.set("twtxt", "character_warning", "0")
    config_parser.set("twtxt", "limit_timeline", "20")
    config_parser.set("twtxt", "timeline_update_interval", "10")
    config_parser.set("twtxt", "use_abs_time", "false")
    config_parser.set("twtxt", "timeout", "5.0")
    config_parser.set("twtxt", "sorting", "descending")
    config_parser.set("twtxt", "pre_tweet_hook", "")
    config_parser.set("twtxt", "post_tweet_hook", "")

    # Set up following section if news sources are provided
    if add_news:
        config_parser.add_section("following")
        # If add_news is True, add the default twtxt news source
        if add_news is True:
            config_parser.set("following", "twtxt", "https://buckket.org/twtxt_news.txt")
        else:
            # If add_news is a list, add each source
            for source in add_news:
                config_parser.set("following", source["nick"], source["url"])

    # Create directory if it doesn't exist
    os.makedirs(os.path.dirname(cfgfile), exist_ok=True)

    # Write to file
    with open(cfgfile, "w") as config_file:
        config_parser.write(config_file)
