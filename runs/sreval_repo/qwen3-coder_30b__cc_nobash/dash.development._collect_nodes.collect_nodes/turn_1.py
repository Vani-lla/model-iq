def collect_nodes(metadata, base="", nodes=None):
    if nodes is None:
        nodes = []

    if not isinstance(metadata, dict):
        return nodes

    m_name = metadata.get("name")
    m_value = metadata.get("value", {})

    if is_node(m_name):
        nodes.append(base)
    elif is_shape(m_name):
        nodes = collect_nodes(m_value, base, nodes)
    elif m_name == "union":
        nodes = collect_union(m_value, base, nodes)
    elif m_name == "arrayOf":
        nodes = collect_array(m_value, base, nodes)
    elif m_name == "objectOf":
        nodes = collect_object(m_value, base, nodes)

    return nodes
