def to_plotly_json(self):
    props = {
        p: getattr(self, p)
        for p in self._prop_names  # pylint: disable=no-member
        if hasattr(self, p)
    }
    
    # Ensure all standard properties from _prop_names are included
    for prop_name in self._prop_names:  # pylint: disable=no-member
        if prop_name not in props:
            props[prop_name] = getattr(self, prop_name, None)
    
    # Include wildcard properties (data-* and aria-*)
    for attr_name in dir(self):
        if attr_name.startswith(("data-", "aria-")):
            props[attr_name] = getattr(self, attr_name)
    
    as_json = {
        "props": props,
        "type": self._type,  # pylint: disable=no-member
        "namespace": self._namespace,  # pylint: disable=no-member
    }

    return as_json
