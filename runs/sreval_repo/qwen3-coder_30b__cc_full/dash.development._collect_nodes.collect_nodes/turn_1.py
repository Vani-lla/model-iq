def collect_nodes(metadata, base="", nodes=None):
    nodes = nodes or []

    if not isinstance(metadata, dict):
        return nodes

    for prop_name, value in metadata.items():
        if base:
            key = f"{base}.{prop_name}"
        else:
            key = prop_name

        # Check if this is a node
        if isinstance(value, dict) and "type" in value:
            t_value = value["type"]
            if is_node(t_value):
                nodes.append(key)
        else:
            # If it's not a dict with type, check if it's a node directly
            if is_node(value):
                nodes.append(key)

        # Continue traversing nested structures
        if isinstance(value, dict) and "value" in value:
            nodes = collect_nodes(value["value"], key, nodes)

    return nodes
