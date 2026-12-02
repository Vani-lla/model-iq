def add(self, translations, merge=True):
    """Add the given translations to this catalog.

    :param translations: the `Translations` instance with the messages to add
    :param merge: if True, merge the translations (messages override existing);
                  if False, replace the existing translations entirely
    :return: the `Translations` instance (``self``) so that calls can be easily chained
    :rtype: `Translations`
    """
    domain = getattr(translations, 'domain', self.DEFAULT_DOMAIN)

    # If merging is enabled and the new translations' domain matches an 
    # existing domain in the catalog, merge the new translations into the 
    # existing domain
    if merge and domain in self._domains:
        self._domains[domain].merge(translations)
    elif not merge or domain not in self._domains:
        # If merging is disabled or the domain does not exist in the catalog,
        # add the new translations as a separate domain and set up a fallback
        # to the current catalog
        if hasattr(translations, 'add_fallback'):
            translations.add_fallback(self)
        self._domains[domain] = translations

    # Update plural rule if needed
    if (domain == self.DEFAULT_DOMAIN and 
        self.plural == DEFAULT_PLURAL and 
        translations.plural != DEFAULT_PLURAL):
        self.plural = translations.plural

    return self
