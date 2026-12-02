def refactor_dataframes(conn, dataframes, foreign_keys, index_fts):
    lookup_tables = {}
    
    # Process each dataframe
    for dataframe in dataframes:
        # Only process columns that are explicitly listed in foreign_keys
        for column, (table_name, value_column) in foreign_keys.items():
            if column in dataframe.columns:
                # Create or get lookup table
                lookup_table = lookup_tables.get(table_name)
                if lookup_table is None:
                    lookup_table = LookupTable(
                        conn=conn,
                        table_name=table_name,
                        value_column=value_column,
                        index_fts=index_fts,
                    )
                    lookup_tables[table_name] = lookup_table
                
                # Apply the lookup replacement to this specific column
                dataframe[column] = dataframe[column].apply(lookup_table.id_for_value)
    
    return dataframes
