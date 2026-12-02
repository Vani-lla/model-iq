def to_diff_tuple(self) -> Any:
    # Return a list of tuples, each describing a single modification
    col_diff = []

    if self.modify_type is not None:
        col_diff.append(
            (
                "modify_type",
                self.schema,
                self.table_name,
                self.column_name,
                {
                    "existing_nullable": self.existing_nullable,
                    "existing_server_default": self.existing_server_default,
                    "existing_comment": self.existing_comment,
                },
                self.existing_type,
                self.modify_type,
            )
        )

    if self.modify_nullable is not None:
        col_diff.append(
            (
                "modify_nullable",
                self.schema,
                self.table_name,
                self.column_name,
                {
                    "existing_type": self.existing_type,
                    "existing_server_default": self.existing_server_default,
                    "existing_comment": self.existing_comment,
                },
                self.existing_nullable,
                self.modify_nullable,
            )
        )

    if self.modify_server_default is not False:
        col_diff.append(
            (
                "modify_default",
                self.schema,
                self.table_name,
                self.column_name,
                {
                    "existing_nullable": self.existing_nullable,
                    "existing_type": self.existing_type,
                    "existing_comment": self.existing_comment,
                },
                self.existing_server_default,
                self.modify_server_default,
            )
        )

    if self.modify_comment is not False:
        col_diff.append(
            (
                "modify_comment",
                self.schema,
                self.table_name,
                self.column_name,
                {
                    "existing_nullable": self.existing_nullable,
                    "existing_type": self.existing_type,
                    "existing_server_default": self.existing_server_default,
                },
                self.existing_comment,
                self.modify_comment,
            )
        )

    if self.modify_name is not None:
        col_diff.append(
            (
                "modify_name",
                self.schema,
                self.table_name,
                self.column_name,
                {
                    "existing_type": self.existing_type,
                    "existing_nullable": self.existing_nullable,
                    "existing_server_default": self.existing_server_default,
                    "existing_comment": self.existing_comment,
                },
                self.column_name,  # old name
                self.modify_name,   # new name
            )
        )

    return col_diff
