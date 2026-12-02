@classmethod
def create_config(cls, cfgfile, nick, twtfile, twturl, disclose_identity, add_news):
    cfgfile_dir = os.path.dirname(cfgfile)
    if not os.path.exists(cfgfile_dir):
        os.makedirs(cfgfile_dir)

    cfg = configparser.ConfigParser()

    conf = cls(cfgfile, cfg)
    conf.write_config()
    return conf
