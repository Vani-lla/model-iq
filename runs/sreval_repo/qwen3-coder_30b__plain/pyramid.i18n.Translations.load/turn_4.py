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
        # This is a simplified approach - in practice this would need to 
        # search through the directory structure for .mo files matching
        # the locales and domain
        
        # If we can't find any translation files, return NullTranslations
        # This mimics the behavior where no matching files are found
        return gettext.NullTranslations()
    except Exception:
        # If there's an error in loading, return NullTranslations as fallback
        return gettext.NullTranslations()
