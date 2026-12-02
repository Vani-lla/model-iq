def add(self, translations, merge=True):
    """Add the given translations to this catalog.

    :param translations: the `Translations` instance with the messages to add
    :param merge: if True, merge the translations (messages override existing);
                  if False, replace the existing translations entirely
    :return: the `Translations` instance (``self``) so that calls can be easily chained
    :rtype: `Translations`
    """
    if merge:
        return self.merge(translations)
    else:
        # Replace existing catalog with the new one
        self._catalog = translations._catalog.copy()
        if isinstance(translations, Translations):
            self.files = translations.files[:]
        return self
