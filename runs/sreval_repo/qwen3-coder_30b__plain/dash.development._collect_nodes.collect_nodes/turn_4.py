def collect_nodes(metadata, base="", nodes=None):
    nodes = nodes or []

    for prop_name, value in metadata.items():
        if base:
            key = f"{base}.{prop_name}"
        else:
            key = prop_name
        
        # Only include keys that are identified as "node" type
        t_value = value.get("type", value)
        if isinstance(t_value, dict) and "value" in t_value:
            if isinstance(t_value["value"], dict):
                # Recursively collect nested nodes
                nodes = collect_nodes(t_value["value"], key, nodes)
        elif is_node(value.get("type", value)):
            # Only add to nodes list if it's a node type
            nodes.append(key)

    return nodes
