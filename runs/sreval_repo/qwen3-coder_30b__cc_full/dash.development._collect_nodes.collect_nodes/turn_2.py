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
            elif is_shape(t_value):
                # Recursively collect from nested structure
                nodes = collect_nodes(value.get("value", {}), key, nodes)
            elif t_value == "arrayOf":
                nodes = collect_array(value, key, nodes)
            elif t_value == "objectOf":
                nodes = collect_object(value, key, nodes)
            elif t_value == "union":
                nodes = collect_union(value, key, nodes)
        else:
            # If it's not a dict with type, check if it's a node directly
            if is_node(value):
                nodes.append(key)

    return nodes
