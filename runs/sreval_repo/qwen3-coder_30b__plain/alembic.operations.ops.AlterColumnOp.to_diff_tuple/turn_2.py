def to_diff_tuple(self) -> Any:
    col_diff = []
    schema, tname, cname = self.schema, self.table_name, self.column_name

    # Check if there are any modifications
    has_changes = (self.modify_type is not None or 
                   self.modify_nullable is not None or 
                   self.modify_server_default is not False or 
                   self.modify_comment is not False)
    
    if has_changes:
        existing_attrs = {
            "existing_type": self.existing_type,
            "existing_nullable": self.existing_nullable,
            "existing_server_default": self.existing_server_default,
            "existing_comment": self.existing_comment,
        }
        
        # Create separate entries for each modified property
        if self.modify_type is not None:
            col_diff.append((
                "modify_column",
                schema,
                tname,
                cname,
                existing_attrs,
                {"type": self.modify_type}
            ))
            
        if self.modify_nullable is not None:
            col_diff.append((
                "modify_column",
                schema,
                tname,
                cname,
                existing_attrs,
                {"nullable": self.modify_nullable}
            ))
            
        if self.modify_server_default is not False:
            col_diff.append((
                "modify_column",
                schema,
                tname,
                cname,
                existing_attrs,
                {"server_default": self.modify_server_default}
            ))
            
        if self.modify_comment is not False:
            col_diff.append((
                "modify_column",
                schema,
                tname,
                cname,
                existing_attrs,
                {"comment": self.modify_comment}
            ))

    return col_diff
