@classmethod
def load(cls, dirname=None, locales=None, domain=DEFAULT_DOMAIN):
    """Load a translation catalog from a specified directory using a given list of locales and a message domain.

    :param dirname: The directory path to load translations from
    :param locales: A list of locale names to try
    :param domain: The message domain to use
    :return: A Translations instance
    """
    if dirname is None:
        return cls()

    if locales is None:
        locales = ['en']

    # Use default domain if domain is falsy
    if not domain:
        domain = cls.DEFAULT_DOMAIN

    translations = cls()
    translations._catalog = {}

    # Ensure locales is a list and normalize to strings
    if not isinstance(locales, (list, tuple)):
        locales = [locales]

    # Normalize locales to strings
    normalized_locales = []
    for locale in locales:
        if hasattr(locale, 'language'):  # Locale object
            normalized_locales.append(str(locale))
        else:  # String or other
            normalized_locales.append(str(locale))

    found_files = False
    for locale_name in normalized_locales:
        # Try to find the locale directory
        locale_dir = os.path.join(dirname, locale_name)
        if not os.path.isdir(locale_dir):
            continue

        messages_dir = os.path.join(locale_dir, 'LC_MESSAGES')
        if not os.path.isdir(messages_dir):
            continue

        # Look for .mo files in the messages directory
        for filename in os.listdir(messages_dir):
            if filename.endswith('.mo'):
                filepath = os.path.join(messages_dir, filename)
                with open(filepath, 'rb') as fp:
                    # Create a new translations object for this file
                    domain_translations = cls(fp, domain)
                    translations.add(domain_translations)
                    found_files = True

    # If no translation files were found, return a NullTranslations instance
    if not found_files:
        import gettext
        return gettext.NullTranslations()

    return translations
