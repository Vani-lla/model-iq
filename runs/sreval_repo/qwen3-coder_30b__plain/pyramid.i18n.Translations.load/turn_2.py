def load(cls, dirname=None, locales=None, domain=DEFAULT_DOMAIN):
    """
    Load a translation catalog from a specified directory using a given 
    list of locales and a message domain.
    
    :param dirname: The directory containing the translation files
    :param locales: A list of locale names to load translations for (can be strings or Locale objects)
    :param domain: The message domain to use (default is 'messages')
    :return: A Translations object with loaded catalogs
    """
    if dirname is None:
        return cls()
    
    if locales is None:
        locales = ['en']  # default to English if no locales specified
    
    # Normalize locales to strings
    normalized_locales = []
    for locale in locales:
        if hasattr(locale, 'language'):  # Locale object
            normalized_locales.append(str(locale))
        else:  # String locale
            normalized_locales.append(str(locale))
    
    translations = cls(domain=domain)
    
    for locale in normalized_locales:
        locale_dir = os.path.join(dirname, locale)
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
                    domain_translations = cls(fp, domain=domain)
                    # Add it to our main translations object
                    translations.add(domain_translations)
    
    return translations
