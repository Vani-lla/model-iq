def to_plotly_json(self):
    # Gather all properties into props dictionary
    props = {}

    # Add all standard properties that are not None or undefined
    for prop_name in getattr(self, '_prop_names', []):
        value = getattr(self, prop_name, None)
        if value is not None and value != self.UNDEFINED:
            props[prop_name] = value

    # Add wildcard properties (data-* and aria-*)
    valid_wildcards = getattr(self, '_valid_wildcard_attributes', [])
    for key, value in self.__dict__.items():
        # Skip internal attributes that start with underscore
        if key.startswith('_'):
            continue
        # Check if the key starts with any of the valid wildcards
        if any(key.startswith(wc) for wc in valid_wildcards) and \
           value is not None and value != self.UNDEFINED:
            props[key] = value

    # Create the final JSON structure with exactly three top-level keys
    as_json = {
        "props": props,
        "type": self._type,  # pylint: disable=no-member
        "namespace": self._namespace,  # pylint: disable=no-member
    }

    return as_json
