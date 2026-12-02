def to_plotly_json(self):
    # Add normal properties
    result = {}
    result["type"] = self._type
    result["namespace"] = self._namespace
    result["props"] = {}

    # Get all props that are not undefined
    if hasattr(self, '_prop_names'):
        for prop_name in self._prop_names:
            prop_value = getattr(self, prop_name, None)
            # Include the property if it's not the UNDEFINED sentinel
            if prop_value != self.UNDEFINED:
                result["props"][prop_name] = prop_value

    # Handle wildcard attributes
    if hasattr(self, '_valid_wildcard_attributes'):
        for key, value in self.__dict__.items():
            if any(key.startswith(wc_attr) for wc_attr in self._valid_wildcard_attributes):
                result["props"][key] = value

    return result
