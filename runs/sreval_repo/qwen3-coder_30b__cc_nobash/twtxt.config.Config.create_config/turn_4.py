@classmethod
def create_config(cls, cfgfile, nick, twtfile, twturl, disclose_identity, add_news):
    cfgfile_dir = os.path.dirname(cfgfile)
    if not os.path.exists(cfgfile_dir):
        os.makedirs(cfgfile_dir)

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
