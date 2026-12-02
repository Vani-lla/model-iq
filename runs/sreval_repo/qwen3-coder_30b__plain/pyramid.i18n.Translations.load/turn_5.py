@classmethod
def load(cls, dirname=None, locales=None, domain=DEFAULT_DOMAIN):
    if not domain:
        domain = cls.DEFAULT_DOMAIN
    
    # If no directory specified, return a NullTranslations instance
    if not dirname:
        return gettext.NullTranslations()
    
    # Create a new Translations object to populate
    translations = cls(None, domain=domain)
    
    # Try to load from the specified directory
    try:
        # Search through the directory structure for .mo files matching
        # the locales and domain
        for locale in locales or ['']:
            if locale:
                locale_dir = os.path.join(dirname, locale)
            else:
                locale_dir = dirname
                
            if not os.path.isdir(locale_dir):
                continue
                
            messages_dir = os.path.join(locale_dir, 'LC_MESSAGES')
            if not os.path.isdir(messages_dir):
                continue
                
            mo_file = os.path.join(messages_dir, domain + '.mo')
            if os.path.isfile(mo_file):
                with open(mo_file, 'rb') as mofp:
                    # When a matching translation file is found, 
                    # open it in binary mode and load the translations
                    dtrans = cls(mofp, domain=domain)
                    translations.add(dtrans)
                    return translations
        
        # If we can't find any translation files, return NullTranslations
        # This mimics the behavior where no matching files are found
        return gettext.NullTranslations()
    except Exception:
        # If there's an error in loading, return NullTranslations as fallback
        return gettext.NullTranslations()
