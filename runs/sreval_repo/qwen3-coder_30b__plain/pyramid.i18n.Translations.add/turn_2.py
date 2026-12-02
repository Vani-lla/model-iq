def add(self, translations, merge=True):
    domain = getattr(translations, 'domain', self.DEFAULT_DOMAIN)
    
    existing = self._domains.get(domain)
    if merge and existing is not None:
        existing.merge(translations)
    else:
        translations.add_fallback(self)
        self._domains[domain] = translations

    # Update catalog's plural rule if the new translations' domain is the default
    # domain and the catalog's plural rule is the default
    if (domain == self.DEFAULT_DOMAIN and 
        self.plural == DEFAULT_PLURAL and 
        hasattr(translations, 'plural') and 
        translations.plural != DEFAULT_PLURAL):
        self.plural = translations.plural

    return self
