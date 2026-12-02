def collect_nodes(metadata, base="", nodes=None):
    if nodes is None:
        nodes = []
    
    if not metadata:
        return nodes
    
    # Handle the case where metadata is a list (array)
    if isinstance(metadata, list):
        for i, item in enumerate(metadata):
            item_base = f"{base}[{i}]"
            if isinstance(item, dict) and "name" in item:
                collect_array(item, item_base, nodes)
            else:
                nodes.append(item_base)
    # Handle the case where metadata is a dictionary
    elif isinstance(metadata, dict):
        # If it's a node type
        if "name" in metadata and is_node(metadata["name"]):
            nodes.append(base)
        # If it's a shape type
        elif "name" in metadata and is_shape(metadata["name"]):
            collect_nodes(metadata.get("value", {}), base, nodes)
        # If it's an array type
        elif "name" in metadata and metadata["name"] == "arrayOf":
            collect_array(metadata, base, nodes)
        # If it's a union type
        elif "name" in metadata and metadata["name"] == "union":
            collect_union(metadata.get("value", []), base, nodes)
        # If it's an object type
        elif "name" in metadata and metadata["name"] == "objectOf":
            collect_object(metadata, base, nodes)
        # Handle regular objects with properties
        else:
            for key, value in metadata.items():
                if isinstance(value, dict) and "name" in value:
                    key_base = f"{base}.{key}" if base else key
                    collect_nodes(value, key_base, nodes)
                elif isinstance(value, list):
                    key_base = f"{base}.{key}" if base else key
                    for i, item in enumerate(value):
                        item_base = f"{key_base}[{i}]"
                        if isinstance(item, dict) and "name" in item:
                            collect_array(item, item_base, nodes)
                        else:
                            nodes.append(item_base)
                elif value is not None:
                    key_base = f"{base}.{key}" if base else key
                    nodes.append(key_base)
    
    return nodes
