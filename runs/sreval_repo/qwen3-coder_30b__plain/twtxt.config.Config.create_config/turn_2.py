@classmethod
def create_config(cls, cfgfile, nick, twtfile, twturl, disclose_identity, add_news):
    cfgfile_dir = os.path.dirname(cfgfile)
    if not os.path.exists(cfgfile_dir):
        os.makedirs(cfgfile_dir)

    cfg = configparser.ConfigParser()

    # Ensure the "twtxt" section exists
    if not cfg.has_section("twtxt"):
        cfg.add_section("twtxt")
    
    # Set the configuration options
    cfg.set("twtxt", "nick", nick)
    cfg.set("twtxt", "twtfile", twtfile)
    cfg.set("twtxt", "twturl", twturl)
    cfg.set("twtxt", "disclose_identity", str(disclose_identity).lower())
    cfg.set("twtxt", "character_limit", "140")  # Default character limit
    cfg.set("twtxt", "character_warning", "120")  # Default warning threshold

    conf = cls(cfgfile, cfg)
    conf.write_config()
    return conf
