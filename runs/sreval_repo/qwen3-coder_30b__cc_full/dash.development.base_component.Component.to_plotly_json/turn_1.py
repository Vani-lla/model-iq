def to_plotly_json(self):
    # Add normal properties
    result = {}
    result["type"] = self._type
    result["namespace"] = self._namespace

    # Add all properties that are not None or undefined
    for prop_name in getattr(self, '_prop_names', []):
        value = getattr(self, prop_name, None)
        if value is not None and value != self.UNDEFINED:
            result[prop_name] = value

    # Handle children specially - they might be a component or list of components
    if hasattr(self, 'children') and self.children is not None:
        if isinstance(self.children, Component):
            result["children"] = self.children.to_plotly_json()
        elif isinstance(self.children, (list, tuple)):
            result["children"] = [
                child.to_plotly_json() if isinstance(child, Component) else child
                for child in self.children
            ]
        else:
            result["children"] = self.children

    return result
