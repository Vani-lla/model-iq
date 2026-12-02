def collect_nodes(metadata, base="", nodes=None):
    nodes = nodes or []

    for prop_name, value in metadata.items():
        # Support for recursive shapes, the type is directly in the field.
        t_value = value.get("type", value)
        p_type = t_value.get("name")

        if base:
            key = f"{base}.{prop_name}"
        else:
            key = prop_name
            
        if is_node(p_type):
            nodes.append(key)
        elif is_shape(p_type):
            nodes = collect_nodes(t_value["value"], key, nodes)
        elif p_type == "arrayOf":
            nodes = collect_array(t_value, key, nodes)
        elif p_type == "union":
            nodes = collect_union(t_value["value"], key, nodes)
        elif p_type == "objectOf":
            nodes = collect_object(t_value, key, nodes)

    return nodes
