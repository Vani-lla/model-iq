@classmethod
def load(cls, dirname=None, locales=None, domain=None):
    if locales is not None:
        if not isinstance(locales, (list, tuple)):
            locales = [locales]
        locales = [str(locale) for locale in locales]
    if not domain:
        domain = cls.DEFAULT_DOMAIN
    filename = gettext.find(domain, dirname, locales)
    if not filename:
        return gettext.NullTranslations()
    with open(filename, 'rb') as fp:
        return cls(fileobj=fp, domain=domain)
