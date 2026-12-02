def to_diff_tuple(self) -> Tuple[str, Any, Any]:
    result = ["alter_column", self.table_name, self.column_name]
    
    # Only include modifications that are explicitly specified (not None/False)
    if self.modify_nullable is not None:
        result.append(("nullable", self.modify_nullable))
    
    if self.modify_comment is not False:
        result.append(("comment", self.modify_comment))
    
    if self.modify_server_default is not False:
        result.append(("server_default", self.modify_server_default))
    
    if self.modify_name is not None:
        result.append(("name", self.modify_name))
    
    if self.modify_type is not None:
        result.append(("type", self.modify_type))
    
    # Include existing values for comparison
    if self.existing_nullable is not None:
        result.append(("existing_nullable", self.existing_nullable))
    
    if self.existing_comment is not None:
        result.append(("existing_comment", self.existing_comment))
    
    if self.existing_server_default is not False:
        result.append(("existing_server_default", self.existing_server_default))
    
    if self.existing_type is not None:
        result.append(("existing_type", self.existing_type))
    
    # Add any additional keyword arguments
    for key, value in self.kw.items():
        result.append((key, value))
    
    return tuple(result)
