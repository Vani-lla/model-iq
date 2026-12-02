@classmethod
def load(cls, dirname=None, locales=None, domain=DEFAULT_DOMAIN):
    """Load a translation catalog from a specified directory using a given list of locales and a message domain.

    :param dirname: The directory path where translations are stored
    :param locales: A list of locale names (strings or Locale objects) to try
    :param domain: The message domain
    :return: A Translations instance
    """
    if dirname is None:
        return cls()

    if locales is None:
        locales = ['en']

    # Normalize locales to strings
    normalized_locales = []
    for locale in locales:
        if hasattr(locale, 'language'):  # Locale object
            normalized_locales.append(str(locale))
        else:  # String or other
            normalized_locales.append(str(locale))

    # Use default domain if domain is falsy
    if not domain:
        domain = cls.DEFAULT_DOMAIN

    translations = cls()

    found_files = False
    for locale_name in normalized_locales:
        locale_dir = os.path.join(dirname, locale_name)
        if not os.path.isdir(locale_dir):
            continue

        messages_dir = os.path.join(locale_dir, 'LC_MESSAGES')
        if not os.path.isdir(messages_dir):
            continue

        mo_file = os.path.join(messages_dir, '%s.mo' % domain)
        if os.path.isfile(mo_file):
            with open(mo_file, 'rb') as mofp:
                domain_translations = cls(mofp, domain)
                translations.add(domain_translations)
            found_files = True

    # Return NullTranslations if no files were found
    if not found_files:
        return gettext.NullTranslations()

    return translations
