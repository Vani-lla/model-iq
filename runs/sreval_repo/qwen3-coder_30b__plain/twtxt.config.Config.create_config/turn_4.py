@classmethod
def create_config(cls, cfgfile, nick, twtfile, twturl, disclose_identity, add_news):
    # Ensure the directory for the config file exists
    cfgfile_dir = os.path.dirname(cfgfile)
    if cfgfile_dir and not os.path.exists(cfgfile_dir):
        try:
            os.makedirs(cfgfile_dir)
        except OSError as e:
            raise ValueError(f"Cannot create directory for config file: {e}")

    cfg = configparser.ConfigParser()

    cfg.add_section("twtxt")
    cfg.set("twtxt", "nick", nick)
    cfg.set("twtxt", "twtfile", twtfile)
    cfg.set("twtxt", "twturl", twturl)
    cfg.set("twtxt", "disclose_identity", str(disclose_identity))
    cfg.set("twtxt", "character_limit", "140")
    cfg.set("twtxt", "character_warning", "140")

    cfg.add_section("following")
    if add_news:
        cfg.set("following", "twtxt", "https://buckket.org/twtxt_news.txt")

    conf = cls(cfgfile, cfg)
    conf.write_config()
    return conf
