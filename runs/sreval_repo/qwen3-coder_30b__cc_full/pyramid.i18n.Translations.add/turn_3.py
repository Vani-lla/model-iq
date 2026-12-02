def add(self, translations, merge=True):
    """Add the given translations to this catalog.

    :param translations: the `Translations` instance with the messages to add
    :param merge: if True, merge the translations (default behavior);
                  if False, replace existing translations with the new ones
    :return: the `Translations` instance (``self``) so that calls can be easily chained
    :rtype: `Translations`
    """
    if merge:
        return self.merge(translations)
    else:
        # Replace existing translations with the new ones
        if isinstance(translations, gettext.GNUTranslations):
            self._catalog = translations._catalog.copy()
            if isinstance(translations, Translations):
                self.files = translations.files[:]
                self.domain = translations.domain
                # If the new translations have a different plural rule and 
                # we're dealing with the default domain, update it
                if (translations.domain == self.DEFAULT_DOMAIN and 
                    self.plural == DEFAULT_PLURAL and 
                    hasattr(translations, 'plural') and 
                    translations.plural != DEFAULT_PLURAL):
                    self.plural = translations.plural
        return self
