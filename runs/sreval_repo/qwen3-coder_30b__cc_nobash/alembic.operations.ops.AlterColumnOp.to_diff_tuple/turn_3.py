def to_diff_tuple(self) -> Tuple[str, ...]:
    """Convert an AlterColumnOp instance into a data structure that represents 
    the differences between the existing column and the modified column.

    Returns:
        A tuple representing the changes made to the column
    """
    # Return empty tuple if no changes
    if not self.has_changes():
        return ()

    result = []

    # Process each modification type separately with full information
    if self.modify_nullable is not None:
        result.append((
            "nullable",
            self.schema,
            self.table_name,
            self.column_name,
            {"existing_nullable": self.existing_nullable},
            self.existing_nullable,
            self.modify_nullable
        ))

    if self.modify_type is not None:
        result.append((
            "type",
            self.schema,
            self.table_name,
            self.column_name,
            {"existing_type": self.existing_type},
            self.existing_type,
            self.modify_type
        ))

    if self.modify_server_default is not False:
        result.append((
            "server_default",
            self.schema,
            self.table_name,
            self.column_name,
            {"existing_server_default": self.existing_server_default},
            self.existing_server_default,
            self.modify_server_default
        ))

    if self.modify_comment is not False:
        result.append((
            "comment",
            self.schema,
            self.table_name,
            self.column_name,
            {"existing_comment": self.existing_comment},
            self.existing_comment,
            self.modify_comment
        ))

    if self.modify_name is not None:
        result.append((
            "name",
            self.schema,
            self.table_name,
            self.column_name,
            {"existing_name": self.column_name},
            self.column_name,
            self.modify_name
        ))

    # Handle additional keyword arguments that start with "modify_"
    for key, value in self.kw.items():
        if key.startswith("modify_") and not key.endswith("_"):
            # Extract the actual attribute name (remove "modify_" prefix)
            attr_name = key[7:]  # Remove "modify_" prefix
            # Determine existing property based on attribute name
            existing_attr_name = f"existing_{attr_name}"
            existing_value = getattr(self, existing_attr_name, None)
            result.append((
                attr_name,
                self.schema,
                self.table_name,
                self.column_name,
                {existing_attr_name: existing_value},
                existing_value,
                value
            ))

    return tuple(result)
