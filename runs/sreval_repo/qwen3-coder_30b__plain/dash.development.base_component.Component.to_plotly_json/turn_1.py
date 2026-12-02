def to_plotly_json(self):
    # Add normal properties
    props = {}
    for prop_name in self._prop_names:
        if hasattr(self, prop_name):
            prop_value = getattr(self, prop_name)
            # Handle special cases for JSON serialization
            if isinstance(prop_value, Component):
                # Recursively convert nested components
                props[prop_name] = prop_value.to_plotly_json()
            elif isinstance(prop_value, (list, tuple)):
                # Handle lists/tuples of components or other serializable items
                serialized_items = []
                for item in prop_value:
                    if isinstance(item, Component):
                        serialized_items.append(item.to_plotly_json())
                    else:
                        serialized_items.append(item)
                props[prop_name] = serialized_items
            else:
                # For simple types, use the value directly
                props[prop_name] = prop_value

    # Add the component type and namespace
    result = {
        "type": self._type,
        "namespace": self._namespace,
        "props": props
    }

    # Handle children specifically
    if hasattr(self, 'children'):
        children = getattr(self, 'children')
        if children is not None:
            if isinstance(children, Component):
                result["children"] = [children.to_plotly_json()]
            elif isinstance(children, (list, tuple)):
                result["children"] = [
                    child.to_plotly_json() if isinstance(child, Component) else child
                    for child in children
                ]
            else:
                result["children"] = children

    return result
