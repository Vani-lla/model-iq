def add(self, translations, merge=True):
    domain = getattr(translations, 'domain', self.DEFAULT_DOMAIN)
    
    existing = self._domains.get(domain)
    if merge and existing is not None:
        existing.merge(translations)
    else:
        # Add as separate domain with fallback to current catalog
        self._domains[domain] = translations
        # Set up fallback to current catalog
        translations._fallback = self
        
    return self
