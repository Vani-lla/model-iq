def to_diff_tuple(self) -> Any:
    # Return a tuple representing the changes being made to the column
    changes = []

    if self.modify_nullable is not None:
        changes.append(("nullable", self.modify_nullable))

    if self.modify_comment is not False:
        changes.append(("comment", self.modify_comment))

    if self.modify_server_default is not False:
        changes.append(("server_default", self.modify_server_default))

    if self.modify_type is not None:
        changes.append(("type", self.modify_type))

    if self.modify_name is not None:
        changes.append(("name", self.modify_name))

    # Handle additional keyword arguments that start with "modify_"
    for kw, value in self.kw.items():
        if kw.startswith("modify_"):
            changes.append((kw[7:], value))  # Remove "modify_" prefix

    return ("alter_column", self.table_name, self.column_name, changes)
