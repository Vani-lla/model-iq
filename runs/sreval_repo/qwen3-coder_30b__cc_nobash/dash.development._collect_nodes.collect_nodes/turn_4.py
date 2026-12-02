def collect_nodes(metadata, base="", nodes=None):
    nodes = nodes or []

    for prop_name, value in metadata.items():
        if base:
            key = f"{base}.{prop_name}"
        else:
            key = prop_name

        # Only focus on constructing dot notation paths
        # Add all keys with their full dot notation paths
        nodes.append(key)

        # Simple nested structure handling for dot notation
        t_value = value.get("type", value)
        if isinstance(t_value, dict) and "value" in t_value:
            if isinstance(t_value["value"], dict):
                nodes = collect_nodes(t_value["value"], key, nodes)

    return nodes
