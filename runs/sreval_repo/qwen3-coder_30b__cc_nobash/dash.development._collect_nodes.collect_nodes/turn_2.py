def collect_nodes(metadata, base="", nodes=None):
    if nodes is None:
        nodes = []

    if not isinstance(metadata, dict):
        return nodes

    # Handle the case where metadata itself is a node
    m_name = metadata.get("name")
    m_value = metadata.get("value", {})

    if is_node(m_name):
        nodes.append(base)
    elif is_shape(m_name):
        # For shapes, recursively collect from the value
        if isinstance(m_value, dict):
            for prop_name, prop_value in m_value.items():
                if base:
                    key = f"{base}.{prop_name}"
                else:
                    key = prop_name
                # Recursively process each property
                nodes = collect_nodes(prop_value, key, nodes)
    elif m_name == "union":
        # For unions, process each type in the union
        if isinstance(m_value, list):
            for item in m_value:
                if isinstance(item, dict) and "name" in item:
                    nodes = collect_nodes(item, base, nodes)
    elif m_name == "arrayOf":
        # For arrays, process the array element type
        if isinstance(m_value, dict) and "name" in m_value:
            nodes = collect_nodes(m_value, base + "[]", nodes)
    elif m_name == "objectOf":
        # For objects, process the object value
        if isinstance(m_value, dict):
            nodes = collect_nodes(m_value, base + "{}", nodes)

    # Also handle properties in metadata (for shape types)
    if m_name == "shape" or m_name == "exact":
        for prop_name, prop_value in m_value.items():
            if base:
                key = f"{base}.{prop_name}"
            else:
                key = prop_name
            nodes = collect_nodes(prop_value, key, nodes)

    return nodes
