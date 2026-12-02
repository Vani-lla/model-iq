def to_diff_tuple(self) -> Tuple[str, ...]:
    """Convert an AlterColumnOp instance into a data structure that represents 
    the differences between the existing column and the modified column.

    Returns:
        A tuple representing the changes made to the column
    """
    result = ["alter_column", self.table_name, self.column_name]

    # Add information about what has changed
    if self.modify_nullable is not None:
        result.append(("nullable", self.modify_nullable))

    if self.modify_type is not None:
        result.append(("type", self.modify_type))

    if self.modify_server_default is not False:
        result.append(("server_default", self.modify_server_default))

    if self.modify_comment is not False:
        result.append(("comment", self.modify_comment))

    if self.modify_name is not None:
        result.append(("name", self.modify_name))

    # Handle additional keyword arguments that start with "modify_"
    for key, value in self.kw.items():
        if key.startswith("modify_") and not key.endswith("_"):
            # Extract the actual attribute name (remove "modify_" prefix)
            attr_name = key[7:]  # Remove "modify_" prefix
            result.append((attr_name, value))

    return tuple(result)
